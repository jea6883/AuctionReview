"""Client for the LGBS tax-sale API (taxsales.lgbs.com).

The map site is backed by a plain JSON REST API:
  GET /api/property_sales/?county=...&state=...&sale_type=...&limit=&offset=
  GET /api/property_sales/{uid}/          (full record: judgment, legal desc, ...)

Detail records are cached on disk so monthly re-runs only fetch what changed.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

from . import config


def _get_json(url: str, retries: int = 3) -> dict:
    req = urllib.request.Request(url, headers={"User-Agent": config.USER_AGENT})
    last_err: Exception | None = None
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as err:
            last_err = err
            time.sleep(2 ** attempt)
    raise RuntimeError(f"Failed to fetch {url}: {last_err}")


def fetch_listings(county: str = config.COUNTY,
                   state: str = config.STATE,
                   sale_types: str = config.SALE_TYPES,
                   limit: int | None = None) -> list[dict]:
    """Fetch every listing for the county, following pagination."""
    params = {
        "county": county,
        "state": state,
        "sale_type": sale_types,
        # Stable ordering matters: the API's default order shifts between pages,
        # which makes offset pagination return duplicates and drop rows.
        "ordering": "uid",
        "limit": min(config.PAGE_SIZE, limit) if limit else config.PAGE_SIZE,
        "offset": 0,
    }
    url = config.LGBS_BASE + "?" + urllib.parse.urlencode(params)
    results: list[dict] = []
    while url:
        page = _get_json(url)
        results.extend(page.get("results", []))
        if limit and len(results) >= limit:
            return results[:limit]
        url = page.get("next")
        # API returns http:// next-links; keep everything on TLS.
        if url and url.startswith("http://"):
            url = "https://" + url[len("http://"):]
    # Belt and suspenders: dedupe by uid in case pagination still overlaps.
    seen: set[int] = set()
    unique = []
    for item in results:
        if item["uid"] not in seen:
            seen.add(item["uid"])
            unique.append(item)
    return unique


def _cache_path(uid: int) -> Path:
    return config.CACHE_DIR / f"{uid}.json"


def fetch_detail(uid: int, force: bool = False) -> dict:
    """Fetch the full record for one property, using the disk cache."""
    path = _cache_path(uid)
    if not force and path.exists():
        age_days = (time.time() - path.stat().st_mtime) / 86400
        if age_days < config.CACHE_TTL_DAYS:
            return json.loads(path.read_text(encoding="utf-8"))
    detail = _get_json(f"{config.LGBS_BASE}{uid}/")
    config.CACHE_DIR.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(detail), encoding="utf-8")
    time.sleep(config.DETAIL_DELAY_SECONDS)
    return detail


def fetch_all(county: str = config.COUNTY,
              state: str = config.STATE,
              sale_types: str = config.SALE_TYPES,
              with_details: bool = True,
              limit: int | None = None,
              progress=None) -> list[dict]:
    """Fetch listings and merge in cached/fresh detail records."""
    listings = fetch_listings(county, state, sale_types, limit)
    if not with_details:
        return listings
    merged = []
    for i, item in enumerate(listings):
        try:
            detail = fetch_detail(item["uid"])
            item = {**item, **detail}
        except RuntimeError:
            item = {**item, "_detail_error": True}
        merged.append(item)
        if progress and (i + 1) % 25 == 0:
            progress(i + 1, len(listings))
    return merged
