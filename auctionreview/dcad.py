"""Client for Dallas Central Appraisal District (DCAD) appraisal-roll data.

DCAD publishes no API, and its robots.txt disallows the per-account record
pages (``Disallow:/Acct``), so this module does not scrape them. Instead it
uses DCAD's published bulk data products, which are the polite and far more
robust option: one download per month covers every account in the county.

  https://www.dallascad.org/DataProducts.aspx
    -> ViewPDFs.aspx?type=3&id=<unc path>   (zip of comma-delimited tables)

Two datasets are used, in precedence order (config.DCAD_DATASETS):

  certified  DCAD<year>_CERTIFIED_<mmddyyyy>.zip — the certified appraisal
             roll. This is the only file with populated market values; the
             in-progress roll carries TOT_VAL = 0 until certification.
  current    DCAD<year>_CURRENT.zip — "most current ownership". Fresher owner
             and parcel data, and it covers accounts (re-plats, new splits)
             that the certified roll misses, but it has no values yet.

Merging is field-level: the first dataset that supplies a non-empty value
wins. Putting ``certified`` first means values come from the certified roll
while ``current`` fills in accounts and fields the certified roll lacks.

Tables consumed (all keyed on ACCOUNT_NUM, which is exactly the LGBS feed's
``account_nbr``):

  ACCOUNT_APPRL_YEAR  market/improvement/land value, SPTD class code
  ACCOUNT_INFO        owner name, legal description, deed transfer date
  LAND                land area + unit of measure, zoning, ag-use indicator
  RES_DETAIL          year built, living area, unit count
  ACCT_EXEMPT_VALUE   granted exemptions (homestead, ag, over-65, total)
  APPLIED_STD_EXEMPT  homestead effective date

Per-account records are cached on disk exactly like lgbs.py's detail cache, so
a re-run never re-opens the bulk archive for an account it already has.

Nothing in here is allowed to break the pipeline: every entry point returns
None (and logs) rather than raising, and every field is optional.
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from html.parser import HTMLParser
from pathlib import Path

from . import config

# DCAD ships one row per account with EXEMPTION_CD 18 ("CHILD CARE FACILITY")
# and zero applied value — it is a placeholder present on ~94% of accounts, not
# a real exemption. Code 19 ("BPP EXEMPTION") is business personal property.
# Both are dropped so the exemption list means something.
PLACEHOLDER_EXEMPT_CODES = {"18", "19"}
HOMESTEAD_EXEMPT_CODE = "1"
AG_EXEMPT_CODE = "7"
TOTAL_EXEMPT_CODE = "14"

SQFT_PER_ACRE = 43560.0

# Some LAND rows carry AREA_UOM_DESC = "UNASSIGNED". The number is often a
# square-foot figure but DCAD does not say so, and guessing the unit on the one
# field the whole buildability call rests on is not acceptable. Those rows keep
# the raw number and report land_sqft = None.
_UOM_SQFT = "SQUARE FEET"
_UOM_ACRE = "ACRE"

csv.field_size_limit(10_000_000)


def _log(msg: str) -> None:
    print(f"  dcad: {msg}", file=sys.stderr)


# ---------------------------------------------------------------------------
# Locating and downloading the bulk archives
# ---------------------------------------------------------------------------

class _LinkParser(HTMLParser):
    """Collect every href on the Data Products page."""

    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            for key, value in attrs:
                if key == "href" and value:
                    self.hrefs.append(value)


def _get(url: str, retries: int = 3, timeout: int = 60) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": config.USER_AGENT})
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError) as err:
            last_err = err
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Failed to fetch {url}: {last_err}")


def dataset_url(kind: str) -> tuple[str, str]:
    """Find the newest bulk archive of `kind` ('certified' or 'current').

    Returns (url, filename). The filenames embed a year and certification date
    that change annually, so they are discovered from the page rather than
    hard-coded.
    """
    page = _get(config.DCAD_DATA_PRODUCTS_URL).decode("utf-8", "replace")
    parser = _LinkParser()
    parser.feed(page)

    if kind == "certified":
        pattern = re.compile(r"DCAD(\d{4})_CERTIFIED_\d+\.zip$", re.I)
    elif kind == "current":
        pattern = re.compile(r"DCAD(\d{4})_CURRENT\.zip$", re.I)
    else:
        raise RuntimeError(f"unknown DCAD dataset kind: {kind}")

    best: tuple[int, str, str] | None = None
    for href in parser.hrefs:
        if "ViewPDFs.aspx" not in href:
            continue
        _, _, raw_id = href.partition("id=")
        if not raw_id:
            continue
        file_id = urllib.parse.unquote(raw_id)
        name = file_id.replace("\\", "/").rsplit("/", 1)[-1]
        match = pattern.search(name)
        if not match:
            continue
        # BPP (business personal property) rolls share the naming scheme.
        if "_BPP_" in name.upper():
            continue
        year = int(match.group(1))
        if best is None or year > best[0]:
            # The hrefs on the page carry the raw UNC path, complete with
            # backslashes and spaces, so the id has to be percent-encoded
            # before it can go on the wire.
            url = urllib.parse.urljoin(config.DCAD_DATA_PRODUCTS_URL,
                                       "ViewPDFs.aspx?type=3&id=" + urllib.parse.quote(file_id))
            best = (year, url, name)

    if best is None:
        raise RuntimeError(f"no '{kind}' dataset link found on {config.DCAD_DATA_PRODUCTS_URL}")
    return best[1], best[2]


def fetch_bulk_file(kind: str, force: bool = False) -> Path:
    """Download (or reuse) the bulk archive for `kind`, honouring the TTL."""
    config.DCAD_DIR.mkdir(parents=True, exist_ok=True)

    # A cached archive of this kind that is still fresh is used as-is, so the
    # common monthly re-run does not re-download ~200 MB.
    pattern = "DCAD*_CERTIFIED_*.zip" if kind == "certified" else "DCAD*_CURRENT.zip"
    existing = sorted(config.DCAD_DIR.glob(pattern))
    if not force and existing:
        newest = max(existing, key=lambda p: p.stat().st_mtime)
        age_days = (time.time() - newest.stat().st_mtime) / 86400
        if age_days < config.DCAD_TTL_DAYS:
            return newest

    url, name = dataset_url(kind)
    path = config.DCAD_DIR / name
    if not force and path.exists():
        age_days = (time.time() - path.stat().st_mtime) / 86400
        if age_days < config.DCAD_TTL_DAYS:
            return path

    _log(f"downloading {name} (this is a large one-per-month download)")
    tmp = path.with_suffix(".part")
    req = urllib.request.Request(url, headers={"User-Agent": config.USER_AGENT})
    with urllib.request.urlopen(req, timeout=180) as resp, open(tmp, "wb") as fh:
        while True:
            chunk = resp.read(1 << 20)
            if not chunk:
                break
            fh.write(chunk)
    tmp.replace(path)
    time.sleep(config.DCAD_DELAY_SECONDS)
    _log(f"downloaded {name} ({path.stat().st_size / 1e6:.0f} MB)")
    return path


# ---------------------------------------------------------------------------
# Reading the archive
# ---------------------------------------------------------------------------

def _rows(archive: zipfile.ZipFile, member: str, accounts: set[str]):
    """Yield (account, {column: value}) for rows whose account is wanted.

    Uses csv.reader plus a positional header map rather than DictReader: these
    tables run to 1.5M rows and the dict construction dominates otherwise.
    """
    try:
        handle = archive.open(member)
    except KeyError:
        _log(f"{member} missing from archive")
        return
    with handle as fh:
        text = io.TextIOWrapper(fh, encoding="utf-8", errors="replace", newline="")
        reader = csv.reader(text)
        try:
            header = next(reader)
        except StopIteration:
            return
        index = {name.strip().upper(): i for i, name in enumerate(header)}
        acct_col = index.get("ACCOUNT_NUM")
        if acct_col is None:
            _log(f"{member} has no ACCOUNT_NUM column")
            return
        width = len(header)
        for row in reader:
            if len(row) <= acct_col:
                continue
            acct = row[acct_col].strip()
            if acct not in accounts:
                continue
            if len(row) < width:
                row = row + [""] * (width - len(row))
            yield acct, {name: row[i] for name, i in index.items()}


def _num(value) -> float | None:
    """DCAD writes empty numerics as '', '.00' or '0'; those mean 'no data'."""
    if value is None:
        return None
    text = str(value).strip().replace(",", "")
    if not text:
        return None
    try:
        result = float(text)
    except ValueError:
        return None
    return result


def _positive(value) -> float | None:
    result = _num(value)
    return result if result and result > 0 else None


def _text(value) -> str | None:
    text = (value or "").strip()
    return text or None


def _empty(value) -> bool:
    """True for 'this field contributes nothing'.

    Deliberately not plain falsiness: 0 and False are meaningful elsewhere, so
    only None, the empty string and the empty list count as absent.
    """
    return value is None or value == "" or value == []


def _extract(zip_path: Path, accounts: set[str]) -> dict[str, dict]:
    """Pull one merged record per wanted account out of a bulk archive."""
    out: dict[str, dict] = {}

    def rec(acct: str) -> dict:
        return out.setdefault(acct, {"account_nbr": acct})

    with zipfile.ZipFile(zip_path) as archive:
        for acct, row in _rows(archive, "ACCOUNT_APPRL_YEAR.CSV", accounts):
            r = rec(acct)
            r["market_value"] = _positive(row.get("TOT_VAL"))
            r["improvement_value"] = _positive(row.get("IMPR_VAL"))
            r["land_value"] = _positive(row.get("LAND_VAL"))
            r["appraisal_year"] = _text(row.get("APPRAISAL_YR"))
            r["sptd_code"] = _text(row.get("SPTD_CODE"))
            # Fallback value: the roll's own record of the last market value it
            # set. Only used when TOT_VAL is empty (in-progress roll).
            r["prev_market_value"] = _positive(row.get("PREV_MKT_VAL"))
            r["prev_market_value_year"] = _text(row.get("PREV_REVAL_YR"))

        for acct, row in _rows(archive, "ACCOUNT_INFO.CSV", accounts):
            r = rec(acct)
            owner = _text(row.get("OWNER_NAME1"))
            owner2 = _text(row.get("OWNER_NAME2"))
            r["owner_name"] = " / ".join(x for x in (owner, owner2) if x) or None
            r["owner_city"] = _text(row.get("OWNER_CITY"))
            r["owner_state"] = _text(row.get("OWNER_STATE"))
            r["deed_transfer_date"] = _text(row.get("DEED_TXFR_DATE"))
            legal = [_text(row.get(f"LEGAL{i}")) for i in range(1, 6)]
            r["dcad_legal_desc"] = " ".join(x for x in legal if x) or None

        # An account can carry several land sections; the parcel's size is
        # their sum, but only when every section shares a usable unit.
        land: dict[str, list[dict]] = {}
        for acct, row in _rows(archive, "LAND.CSV", accounts):
            land.setdefault(acct, []).append(row)
        for acct, sections in land.items():
            r = rec(acct)
            sqft = 0.0
            usable = bool(sections)
            raw_total = 0.0
            uoms, zonings, descs = [], [], []
            ag_use = False
            for row in sections:
                uom = (row.get("AREA_UOM_DESC") or "").strip().upper()
                size = _num(row.get("AREA_SIZE")) or 0.0
                raw_total += size
                uoms.append(uom or "UNASSIGNED")
                if (row.get("AG_USE_IND") or "").strip().upper() == "Y":
                    ag_use = True
                zoning = _text(row.get("ZONING"))
                if zoning:
                    zonings.append(zoning)
                desc = _text(row.get("SPTD_DESC"))
                if desc:
                    descs.append(desc)
                if uom == _UOM_SQFT:
                    sqft += size
                elif uom == _UOM_ACRE:
                    sqft += size * SQFT_PER_ACRE
                else:
                    usable = False
            r["land_area_raw"] = round(raw_total, 2) if raw_total else None
            r["land_area_uom"] = "/".join(sorted(set(uoms))) or None
            r["land_sqft"] = round(sqft, 1) if (usable and sqft > 0) else None
            r["land_acres"] = round(sqft / SQFT_PER_ACRE, 4) if (usable and sqft > 0) else None
            r["land_zoning"] = "; ".join(sorted(set(zonings))) or None
            r["land_use_desc"] = "; ".join(sorted(set(descs))) or None
            r["land_sections"] = len(sections)
            if ag_use:
                r["ag_use_land"] = True

        # RES_DETAIL describes the primary improvement. Vacant accounts either
        # have no row or a row of zeros, so zeros are normalised away.
        for acct, row in _rows(archive, "RES_DETAIL.CSV", accounts):
            r = rec(acct)
            year_built = _positive(row.get("YR_BUILT"))
            living = _positive(row.get("TOT_LIVING_AREA_SF"))
            if year_built and not r.get("year_built"):
                r["year_built"] = int(year_built)
            if living and not r.get("living_area_sqft"):
                r["living_area_sqft"] = int(living)
            units = _positive(row.get("NUM_UNITS"))
            if units and not r.get("num_units"):
                r["num_units"] = int(units)
            cdu = _text(row.get("CDU_RATING_DESC"))
            if cdu and not r.get("condition"):
                r["condition"] = cdu

        for acct, row in _rows(archive, "ACCT_EXEMPT_VALUE.CSV", accounts):
            code = (row.get("EXEMPTION_CD") or "").strip()
            if code in PLACEHOLDER_EXEMPT_CODES:
                continue
            r = rec(acct)
            label = _text(row.get("EXEMPTION"))
            if label:
                r.setdefault("exemptions", [])
                if label not in r["exemptions"]:
                    r["exemptions"].append(label)
            if code == HOMESTEAD_EXEMPT_CODE:
                r["homestead_exemption"] = True
            elif code == AG_EXEMPT_CODE:
                r["ag_exemption"] = True
            elif code == TOTAL_EXEMPT_CODE:
                r["total_exemption"] = True

        for acct, row in _rows(archive, "APPLIED_STD_EXEMPT.CSV", accounts):
            r = rec(acct)
            eff = _text(row.get("HOMESTEAD_EFF_DT"))
            if eff and not r.get("homestead_eff_date"):
                r["homestead_eff_date"] = eff
                r["homestead_exemption"] = True

    return out


# ---------------------------------------------------------------------------
# Manual CSV fallback / override
# ---------------------------------------------------------------------------

def _manual_records() -> dict[str, dict]:
    """Read operator-supplied overrides from data/dcad/manual/*.csv.

    For the handful of accounts DCAD's roll does not carry (re-plats, split
    parcels), or to correct a record by hand. The CSV needs an ``account_nbr``
    column; any other column matching a field this module produces is used
    verbatim. Manual values win over anything in the bulk files.
    """
    out: dict[str, dict] = {}
    manual_dir = config.DCAD_DIR / "manual"
    if not manual_dir.is_dir():
        return out
    numeric = {"land_sqft", "land_acres", "market_value", "improvement_value",
               "land_value", "living_area_sqft", "year_built", "num_units"}
    boolean = {"homestead_exemption", "ag_exemption", "total_exemption"}
    for path in sorted(manual_dir.glob("*.csv")):
        try:
            with open(path, newline="", encoding="utf-8-sig") as fh:
                for row in csv.DictReader(fh):
                    acct = (row.get("account_nbr") or "").strip()
                    if not acct:
                        continue
                    rec = {"account_nbr": acct, "dcad_source": f"manual:{path.name}"}
                    for key, value in row.items():
                        key = (key or "").strip()
                        value = (value or "").strip()
                        if not key or key == "account_nbr" or not value:
                            continue
                        if key in numeric:
                            parsed = _num(value)
                            if parsed is not None:
                                rec[key] = parsed
                        elif key in boolean:
                            rec[key] = value.strip().lower() in ("1", "y", "yes", "true")
                        else:
                            rec[key] = value
                    out[acct] = rec
        except (OSError, csv.Error) as err:
            _log(f"could not read manual override {path.name}: {err}")
    return out


# ---------------------------------------------------------------------------
# Per-account disk cache (same TTL pattern as lgbs.fetch_detail)
# ---------------------------------------------------------------------------

def _cache_path(account: str) -> Path:
    safe = re.sub(r"[^0-9A-Za-z_-]", "_", account)
    return config.DCAD_CACHE_DIR / f"{safe}.json"


def _read_cache(account: str) -> dict | None:
    path = _cache_path(account)
    if not path.exists():
        return None
    age_days = (time.time() - path.stat().st_mtime) / 86400
    if age_days >= config.DCAD_TTL_DAYS:
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def _write_cache(account: str, record: dict) -> None:
    config.DCAD_CACHE_DIR.mkdir(parents=True, exist_ok=True)
    try:
        _cache_path(account).write_text(json.dumps(record), encoding="utf-8")
    except OSError as err:
        _log(f"could not cache {account}: {err}")


def _finalize(record: dict) -> dict:
    """Fill derived fields once the per-dataset merge is done."""
    if record.get("market_value") is None and record.get("prev_market_value"):
        record["market_value"] = record["prev_market_value"]
        record["market_value_year"] = record.get("prev_market_value_year")
        record["market_value_is_prior_roll"] = True
    else:
        record.setdefault("market_value_year", record.get("appraisal_year"))
        record.setdefault("market_value_is_prior_roll", False)

    # A manual override may give only one of the two; keep them consistent so
    # downstream formatting can rely on both being present together.
    if record.get("land_sqft") and not record.get("land_acres"):
        record["land_acres"] = round(record["land_sqft"] / SQFT_PER_ACRE, 4)
    elif record.get("land_acres") and not record.get("land_sqft"):
        record["land_sqft"] = round(record["land_acres"] * SQFT_PER_ACRE, 1)

    record.setdefault("homestead_exemption", False)
    record.setdefault("ag_exemption", False)
    # LAND.AG_USE_IND is a second, independent ag signal; either counts.
    if record.pop("ag_use_land", False):
        record["ag_exemption"] = True
    record.setdefault("total_exemption", False)
    record.setdefault("exemptions", [])
    return record


def lookup(accounts: list[str], force: bool = False, progress=None) -> dict[str, dict]:
    """Return {account_nbr: dcad record} for every account we can resolve.

    Accounts with no DCAD record are simply absent from the result. Any
    failure (network, layout change, unreadable archive) is logged and yields
    an empty/partial result rather than an exception — the pipeline must
    survive DCAD being unavailable.
    """
    wanted = {a.strip() for a in accounts if a and a.strip()}
    if not wanted:
        return {}

    resolved: dict[str, dict] = {}
    missing: set[str] = set()

    def tick() -> None:
        # Same cadence as lgbs's "details 25/532" output.
        if progress and len(resolved) % 25 == 0:
            progress(len(resolved), len(wanted))

    for acct in wanted:
        cached = None if force else _read_cache(acct)
        if cached is not None:
            resolved[acct] = cached
            tick()
        else:
            missing.add(acct)

    if missing:
        merged: dict[str, dict] = {}
        for kind in config.DCAD_DATASETS:
            kind = kind.strip().lower()
            if not kind:
                continue
            try:
                path = fetch_bulk_file(kind, force=force)
            except (RuntimeError, urllib.error.URLError, OSError, TimeoutError) as err:
                _log(f"{kind} dataset unavailable ({err}); continuing without it")
                continue
            try:
                found = _extract(path, missing)
            except (zipfile.BadZipFile, OSError, csv.Error) as err:
                _log(f"could not read {path.name} ({err}); continuing without it")
                continue
            _log(f"{kind}: matched {len(found)} of {len(missing)} accounts")
            for acct, record in found.items():
                record["dcad_source"] = kind
                target = merged.setdefault(acct, {})
                # First dataset to supply a NON-EMPTY field wins (order is
                # config.DCAD_DATASETS), so certified values are not clobbered
                # by the in-progress roll, but a field the certified roll left
                # blank can still be filled from the current one.
                for key, value in record.items():
                    if _empty(value):
                        continue
                    if _empty(target.get(key)):
                        target[key] = value

        for acct, record in merged.items():
            record = _finalize(record)
            resolved[acct] = record
            _write_cache(acct, record)
            tick()

    for acct, record in _manual_records().items():
        if acct in wanted:
            base = dict(resolved.get(acct) or {})
            base.update(record)
            resolved[acct] = _finalize(base)

    return resolved


def enrich(props: list[dict], force: bool = False, progress=None) -> list[dict]:
    """Attach a ``dcad`` record to each property. Never raises.

    Properties with no DCAD match get ``dcad = None``; every downstream reader
    must treat the whole record as optional.
    """
    for prop in props:
        prop.setdefault("dcad", None)
    try:
        records = lookup([p.get("account_nbr") or "" for p in props],
                         force=force, progress=progress)
    except Exception as err:  # never let DCAD break a run
        _log(f"lookup failed ({err.__class__.__name__}: {err}); continuing without DCAD data")
        return props
    matched = 0
    for prop in props:
        acct = (prop.get("account_nbr") or "").strip()
        record = records.get(acct)
        if record:
            prop["dcad"] = record
            matched += 1
    _log(f"enriched {matched} of {len(props)} properties")
    return props
