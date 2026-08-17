"""AuctionReview pipeline entry point.

Usage:
  python run.py                     # full run: fetch, analyze, report
  python run.py --limit 25          # quick test run
  python run.py --no-details        # listing data only (fast, less analysis)
  python run.py --county "TARRANT COUNTY"

Outputs (in ./data):
  report.html      interactive dashboard
  properties.csv   flat export for Excel
  snapshot.json    state used to diff month-over-month changes
  changes.txt      what's new / gone / changed since the last run
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from datetime import date

from auctionreview import analysis, config, dcad, lgbs, report


def export_csv(props: list[dict], path) -> None:
    cols = ["score", "sale_type", "status", "sale_date_only", "prop_address_one",
            "prop_city", "prop_zipcode", "class_label", "account_nbr", "cause_nbr",
            "judgment_date"]
    metric_cols = ["assessed_value", "minimum_bid", "equity_ratio",
                   "est_post_judgment_taxes", "all_in_cost", "est_quick_sale_value",
                   "est_profit_quick_sale", "est_monthly_rent", "gross_rental_yield"]
    # DCAD enrichment — blank when the roll had no record for the account.
    dcad_metric_cols = ["dcad_market_value", "dcad_value_ratio", "current_equity_ratio",
                        "land_sqft", "land_acres", "buildable_signal"]
    dcad_cols = ["homestead_exemption", "ag_exemption", "year_built",
                 "living_area_sqft", "owner_name", "land_zoning"]
    # Struck-off resale clock — blank for anything not held by the taxing units.
    so_cols = ["struck_off_date", "years_held", "asking", "offer_anchor",
               "redemption_deadline", "redemption_expired",
               "limitations_deadline", "limitations_expired"]
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(cols + metric_cols + dcad_metric_cols
                   + ["dcad_" + c for c in dcad_cols]
                   + ["so_" + c for c in so_cols]
                   + ["redemption_period", "redemption_basis", "redemption_conflict",
                      "redemption_likelihood", "high_flags", "medium_flags", "flags"])
        for p in props:
            m = p["metrics"]
            r = p["redemption"]
            d = p.get("dcad") or {}
            so = p.get("struck_off") or {}
            flags = p["flags"]
            w.writerow([p.get(c, "") for c in cols]
                       + [m.get(c, "") for c in metric_cols]
                       + [m.get(c) if m.get(c) is not None else "" for c in dcad_metric_cols]
                       + [d.get(c) if d.get(c) is not None else "" for c in dcad_cols]
                       + [so.get(c) if so.get(c) is not None else "" for c in so_cols]
                       + [r["period"], r.get("basis", ""),
                          "YES" if r.get("contradicts_class") else "",
                          r["likelihood"],
                          sum(1 for f in flags if f["severity"] == "high"),
                          sum(1 for f in flags if f["severity"] == "medium"),
                          "; ".join(f["code"] for f in flags if f["severity"] != "info")])


def struck_off_shortlist(props: list[dict], limit: int = 25) -> str:
    """Rank the taxing units' resale inventory (Tex. Tax Code §34.05).

    Ordered by whether the redemption clock has already run out, then by score.
    Property whose §34.21 period has expired carries no redemption risk at all,
    which is the whole appeal of buying out of this pile rather than at auction.
    """
    rows = [p for p in props if p.get("struck_off")]
    if not rows:
        return "No struck-off inventory in this run."
    rows.sort(key=lambda p: (not p["struck_off"]["redemption_expired"],
                             not p["struck_off"]["limitations_expired"],
                             -p["score"]))

    expired = sum(1 for p in rows if p["struck_off"]["redemption_expired"])
    out = [f"Struck-off inventory — {len(rows)} properties, "
           f"{expired} past the redemption deadline",
           f"Negotiated sale, not auction. {config.STRUCK_OFF_CONTACT}",
           "⚠️ Deadlines are estimated from the struck-off date; the clock legally",
           "   starts when the taxing unit's DEED was filed. Verify in deed records.",
           ""]
    hdr = (f"{'sc':>3} {'asking':>9} {'CADval':>9} {'anchor':>9} {'sqft':>7} "
           f"{'redeem':>7} {'limits':>7}  address")
    out += [hdr, "-" * len(hdr)]
    for p in rows[:limit]:
        so, m = p["struck_off"], p["metrics"]
        val = m.get("dcad_market_value") or m["assessed_value"]
        sq = f"{m['land_sqft']:,.0f}" if m.get("land_sqft") else "?"
        out.append(
            f"{p['score']:>3} {so['asking']:>9,.0f} {val:>9,.0f} "
            f"{(so['offer_anchor'] or 0):>9,.0f} {sq:>7} "
            f"{'EXPIRED' if so['redemption_expired'] else so['redemption_deadline'][:7]:>7} "
            f"{'EXPIRED' if so['limitations_expired'] else so['limitations_deadline'][:7]:>7}  "
            f"{p.get('prop_address_one') or p.get('legal_desc_s', '')[:40]}, {p.get('prop_city', '')}"
        )
    return "\n".join(out)


def diff_snapshot(props: list[dict], path) -> str:
    """Compare with the previous run and describe what changed."""
    current = {str(p["uid"]): {"min_bid": p["metrics"]["minimum_bid"],
                               "sale_date": p.get("sale_date_only"),
                               "sale_type": p.get("sale_type"),
                               "addr": p.get("prop_address_one") or p.get("legal_desc_s", "")[:60]}
               for p in props}
    previous = {}
    if path.exists():
        previous = json.loads(path.read_text(encoding="utf-8")).get("properties", {})
    lines = [f"Run {date.today().isoformat()} — {len(current)} properties "
             f"({len(previous)} last run)"]
    added = sorted(set(current) - set(previous))
    removed = sorted(set(previous) - set(current))
    if added:
        lines.append(f"\nNEW ({len(added)}):")
        lines += [f"  + {current[u]['addr']}  [{current[u]['sale_type']}] uid={u}" for u in added]
    if removed:
        lines.append(f"\nREMOVED — sold, redeemed, or withdrawn ({len(removed)}):")
        lines += [f"  - {previous[u]['addr']}  uid={u}" for u in removed]
    changed = [u for u in set(current) & set(previous)
               if current[u]["sale_date"] != previous[u]["sale_date"]
               or current[u]["min_bid"] != previous[u]["min_bid"]]
    if changed:
        lines.append(f"\nCHANGED sale date or minimum bid ({len(changed)}):")
        lines += [f"  * {current[u]['addr']}: bid {previous[u]['min_bid']}→{current[u]['min_bid']}, "
                  f"date {previous[u]['sale_date']}→{current[u]['sale_date']}" for u in changed]
    if not (added or removed or changed):
        lines.append("No changes since last run.")
    path.write_text(json.dumps({"date": date.today().isoformat(),
                                "properties": current}), encoding="utf-8")
    return "\n".join(lines)


def main() -> int:
    ap = argparse.ArgumentParser(description="Review tax-sale auction properties.")
    ap.add_argument("--county", default=config.COUNTY)
    ap.add_argument("--state", default=config.STATE)
    ap.add_argument("--sale-types", default=config.SALE_TYPES)
    ap.add_argument("--limit", type=int, default=None, help="cap properties (testing)")
    ap.add_argument("--no-details", action="store_true",
                    help="skip per-property detail fetch (faster, weaker analysis)")
    ap.add_argument("--no-dcad", action="store_true",
                    help="skip the DCAD appraisal-roll enrichment (land size, "
                         "exemptions, current market value, owner)")
    ap.add_argument("--struck-off", action="store_true",
                    help="print the taxing units' resale inventory (§34.05) "
                         "ranked by whether the redemption clock has run out")
    args = ap.parse_args()

    config.DATA_DIR.mkdir(parents=True, exist_ok=True)

    print(f"Fetching {args.county}, {args.state} [{args.sale_types}] ...")
    props = lgbs.fetch_all(args.county, args.state, args.sale_types,
                           with_details=not args.no_details, limit=args.limit,
                           progress=lambda i, n: print(f"  details {i}/{n}"))
    print(f"  {len(props)} properties")

    if config.DCAD_ENABLED and not args.no_dcad:
        print("Enriching from the DCAD appraisal roll ...")
        dcad.enrich(props, progress=lambda i, n: print(f"  dcad {i}/{n}"))

    analyzed = sorted((analysis.analyze(p) for p in props),
                      key=lambda p: p["score"], reverse=True)

    html_path = config.DATA_DIR / "report.html"
    html_path.write_text(report.render_html(analyzed, args.county), encoding="utf-8")
    csv_path = config.DATA_DIR / "properties.csv"
    export_csv(analyzed, csv_path)
    changes = diff_snapshot(analyzed, config.DATA_DIR / "snapshot.json")
    (config.DATA_DIR / "changes.txt").write_text(changes, encoding="utf-8")

    print(f"\n{changes}\n")
    print(f"Report : {html_path}")
    print(f"CSV    : {csv_path}")
    if args.struck_off:
        print("\n" + struck_off_shortlist(analyzed))

    top = [p for p in analyzed if p["score"] >= 70][:10]
    if top:
        print("\nTop candidates:")
        for p in top:
            print(f"  [{p['score']}] {p.get('prop_address_one') or p.get('legal_desc_s','')[:50]} "
                  f"({p['class_label']}) bid ${p['metrics']['minimum_bid']:,.0f} "
                  f"/ value ${p['metrics']['assessed_value']:,.0f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
