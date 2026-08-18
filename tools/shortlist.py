"""Re-slice the last pipeline run against the buy box, without refetching.

    python tools/shortlist.py                  # buildable vacant lots
    python tools/shortlist.py --struck-off     # the county's resale inventory
    python tools/shortlist.py --sale-date 2026-09-01
    python tools/shortlist.py --cap 75000 --any-class

Reads `data/properties.csv`, which `run.py` writes. A full run takes twenty
minutes because it fetches every detail record and merges the DCAD roll; this
re-reads that output in a second, so the screens below can be argued with
cheaply. Re-run `run.py` first if you want fresh listings.

The screens encode the strategy in `docs/PROPERTY-TYPES.md` §15 and the
submarket findings in `docs/LAND-MARKET.md` §3 — a buildable vacant lot, under
a cash cap, in a ZIP with enough lot scarcity that it can actually be resold.
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CSV = ROOT / "data" / "properties.csv"

# Cash cap. The binding limit is the buyer's wire limit, not the deal economics
# — struck-off resales allow 30 days to fund and so are not really capped.
DEFAULT_CAP = 50_000.0

# Vacant-lot saturation by ZIP (docs/LAND-MARKET.md §3): the share of
# residential parcels that are ALREADY empty lots. A ZIP where a third of the
# block is vacant has no scarcity to sell into, whatever the price says.
SATURATED = {"75203", "75210", "75215"}
SCARCE = {"75211", "75224", "75227"}

# Flags that disqualify a lot outright rather than merely discount it.
DISQUALIFYING = ("mineral", "undivided", "partial", "no situs", "mobile")


def num(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def yes(value) -> bool:
    return str(value).strip().lower() in ("true", "yes", "y", "1")


def zip5(row: dict) -> str:
    return (row.get("prop_zipcode") or "")[:5]


def load(path: Path) -> list[dict]:
    if not path.exists():
        sys.exit(f"no {path} — run `python run.py` first")
    with open(path, encoding="utf-8-sig", newline="") as fh:
        return list(csv.DictReader(fh))


def screen(rows, args) -> list[dict]:
    out = []
    for r in rows:
        if args.struck_off and not r.get("so_struck_off_date"):
            continue
        if not args.any_class and r.get("class_label") != "Vacant lot / land":
            continue
        if args.sale_date and r.get("sale_date_only") != args.sale_date:
            continue
        price = num(r.get("so_asking")) if args.struck_off else num(r.get("minimum_bid"))
        if not 0 < price <= args.cap:
            continue
        if not args.keep_flagged:
            flags = (r.get("flags") or "").lower()
            if any(bad in flags for bad in DISQUALIFYING):
                continue
            if r.get("buildable_signal") == "SLIVER":
                continue
        r["_price"] = price
        out.append(r)
    if args.struck_off:
        # a clock that has already run out beats any score
        out.sort(key=lambda r: (not yes(r.get("so_redemption_expired")),
                                -num(r["score"])))
    else:
        out.sort(key=lambda r: -num(r["score"]))
    return out


def report(rows, args) -> None:
    label = "struck-off resale inventory" if args.struck_off else "auction + future inventory"
    scope = "" if args.any_class else "vacant lots, "
    print(f"{len(rows)} {scope}{label}, "
          f"{'asking' if args.struck_off else 'bid'} <= ${args.cap:,.0f}"
          + (f", sale date {args.sale_date}" if args.sale_date else ""))
    if args.struck_off:
        print("Negotiated sale under §34.05(i), 30 days to fund — not a same-day wire.")
    print()

    price_head = "asking" if args.struck_off else "bid"
    clock_head = "redeem" if args.struck_off else "period"
    head = (f"{'sc':>3} {price_head:>9} {'CADval':>9} {'sqft':>8} {'bld':>5} "
            f"{'HS':>3} {clock_head:>8} {'zip':>7} {'date':>10}  address")
    print(head)
    print("-" * len(head))

    for r in rows[: args.limit]:
        z = zip5(r)
        mark = "!" if z in SATURATED else ("*" if z in SCARCE else " ")
        sqft = f"{num(r['land_sqft']):,.0f}" if r.get("land_sqft") else "?"
        if args.struck_off:
            clock = "EXPIRED" if yes(r.get("so_redemption_expired")) \
                else (r.get("so_redemption_deadline") or "?")[:7]
        else:
            clock = (r.get("redemption_period") or "?")[:8]
        print(f"{r['score']:>3} {r['_price']:>9,.0f} "
              f"{num(r.get('dcad_market_value')) or num(r.get('assessed_value')):>9,.0f} "
              f"{sqft:>8} {(r.get('buildable_signal') or '?')[:5]:>5} "
              f"{'YES' if yes(r.get('dcad_homestead_exemption')) else '-':>3} "
              f"{clock:>8} {z:>6}{mark} {(r.get('sale_date_only') or '-'):>10}  "
              f"{r.get('prop_address_one') or '(no address)'}, {r.get('prop_city', '')}")

    print(f"\n* scarce-lot ZIP, resells   ! saturated ZIP, sits   "
          f"HS = homestead exemption on the CAD account")
    if not args.struck_off:
        print("period = 180 days vs 2 years under §34.21, confirmed from the CAD record")
    else:
        print("⚠️ EXPIRED is an estimate off the struck-off date; the clock legally starts")
        print("   when the taxing unit's DEED was filed. Confirm in the deed records.")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--csv", type=Path, default=DEFAULT_CSV)
    ap.add_argument("--cap", type=float, default=DEFAULT_CAP,
                    help=f"max bid/asking price (default {DEFAULT_CAP:,.0f})")
    ap.add_argument("--struck-off", action="store_true",
                    help="the taxing units' resale inventory instead of the auction")
    ap.add_argument("--sale-date", metavar="YYYY-MM-DD",
                    help="only properties set for this sale date")
    ap.add_argument("--any-class", action="store_true",
                    help="do not restrict to vacant lots")
    ap.add_argument("--keep-flagged", action="store_true",
                    help="keep slivers and the disqualifying title flags")
    ap.add_argument("--limit", type=int, default=40)
    args = ap.parse_args()

    rows = screen(load(args.csv), args)
    if not rows:
        print("nothing matched — loosen --cap, drop --sale-date, or try --any-class")
        return 0
    report(rows, args)
    return 0


if __name__ == "__main__":
    sys.exit(main())
