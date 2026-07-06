# AuctionReview

Autonomous due-diligence pipeline for Texas tax-foreclosure auctions
(Dallas County by default). Pulls every property from the LGBS tax-sale feed,
runs a Texas-specific underwriting rules engine over each one, and produces an
interactive dashboard + CSV + month-over-month change log.

## What it computes per property

- **Deal score (0–100)** — equity-driven, penalized by risk flags
- **Economics** — minimum bid vs. adjudged value (equity ratio), estimated
  post-judgment taxes (not in the bid!), all-in cost incl. quiet title,
  quick-sale value, flip margin, estimated rent + gross yield
- **Redemption analysis** — 2-year vs 180-day period (Tex. Tax Code §34.21),
  likelihood the owner redeems, and the 25%/50% statutory premium you'd earn
  if they do
- **Risk flags** — negative equity, possible homestead, mobile home,
  undivided interest, mineral-only, condo, partial tract, no situs address,
  stale judgment, sliver-lot value, plus the always-on title risks (deed
  without warranty, surviving IRS/municipal liens)
- **Due-diligence checklist** — auto-completed items + the manual tasks with
  direct links (DCAD, courts portal, deed records, Street View, FEMA, auction
  site). Full methodology in [CHECKLIST.md](CHECKLIST.md).

## Run it

```powershell
# Python 3.12+ — stdlib only, nothing to pip install
& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" run.py

# options
run.py --limit 25            # quick test
run.py --no-details          # skip detail fetches (fast, weaker analysis)
run.py --county "TARRANT COUNTY"
```

Outputs land in `data/`:

| File | What |
|---|---|
| `report.html` | interactive dashboard — filter, sort, click a row for flags + checklist |
| `properties.csv` | flat export for Excel |
| `changes.txt` | new / removed / changed properties since the last run |
| `cache/` | per-property detail cache (3-day TTL) so re-runs are fast |

## Autonomous monthly runs

Dallas sales happen the **first Tuesday of each month** (online at
dallas.texas.sheriffsaleauctions.com). Schedule the pipeline mid-month via
Windows Task Scheduler or a Claude Code `/schedule` routine — see
[docs/INTEGRATIONS.md](docs/INTEGRATIONS.md), which also covers the recommended
API/MCP additions (RentCast AVM, DCAD bulk data, deed-record automation,
FEMA flood, NTREIS licensing).

## Configuration

Copy `.env.example` → `.env` (gitignored). Underwriting assumptions
(quick-sale discount, rent ratio, quiet-title budget, post-judgment tax rate)
are env-tunable; defaults in `auctionreview/config.py`.

## Disclaimers

Screening tool, not legal/tax/investment advice. Assessed values are frozen at
judgment date; redemption periods are inferred from class codes but legally
controlled by CAD exemption status; the deed conveyed at a Texas tax sale is
**without warranty** and title insurance is generally unavailable until
redemption + limitations issues are resolved. Verify everything on the
checklist before bidding.
