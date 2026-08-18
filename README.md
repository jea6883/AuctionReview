# AuctionReview

Autonomous due-diligence pipeline for Texas tax-foreclosure auctions
(Dallas County by default). Pulls every property from the LGBS tax-sale feed,
enriches it from the Dallas CAD appraisal roll, runs a Texas-specific
underwriting rules engine over each one, and produces an interactive dashboard
+ CSV + month-over-month change log.

## What it computes per property

- **Deal score (0–100)** — equity-driven, penalized by risk flags
- **Economics** — minimum bid vs. adjudged value (equity ratio), estimated
  post-judgment taxes (not in the bid!), all-in cost incl. quiet title,
  quick-sale value, flip margin, estimated rent + gross yield
- **DCAD appraisal-roll facts** — land size (sq ft / acres), homestead and
  ag/open-space exemption status, current market value, year built + living
  area, owner of record. See [DCAD enrichment](#dcad-enrichment) below.
- **Redemption analysis** — 2-year vs 180-day period (Tex. Tax Code §34.21),
  **confirmed from the CAD exemption record** rather than guessed from the
  class code, with an explicit flag when the two disagree; likelihood the owner
  redeems, and the 25%/50% statutory premium you'd earn if they do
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
run.py --no-dcad             # skip the DCAD appraisal-roll enrichment
run.py --struck-off          # rank the county's resale inventory (§34.05)
run.py --county "TARRANT COUNTY"
```

Outputs land in `data/`:

| File | What |
|---|---|
| `report.html` | interactive dashboard — filter, sort, click a row for flags + checklist |
| `properties.csv` | flat export for Excel |
| `changes.txt` | new / removed / changed properties since the last run |
| `cache/` | per-property detail cache (3-day TTL) so re-runs are fast |
| `dcad/` | DCAD bulk appraisal-roll archives (~360 MB, 30-day TTL) |
| `dcad_cache/` | per-account extracted CAD records, so re-runs never re-open the archives |

## DCAD enrichment

DCAD publishes no API, and `dallascad.org/robots.txt` disallows `/Acct*` — the
per-account record pages — so the tool does **not** scrape them. It uses DCAD's
published [bulk data products](https://www.dallascad.org/DataProducts.aspx)
instead: one download per month covers every account in the county, keyed on
the same `account_nbr` the LGBS feed already carries.

Two archives are merged, in precedence order:

| Dataset | Supplies | Why both |
|---|---|---|
| `DCAD<yr>_CERTIFIED_<date>.zip` | market values | the in-progress roll carries `TOT_VAL = 0` until certification |
| `DCAD<yr>_CURRENT.zip` | ownership, exemptions, land, improvements | fresher, and it covers re-platted accounts the certified roll misses |

First dataset to supply a non-empty field wins. On the current Dallas inventory
this resolves **534 of 535** properties (certified alone reaches 494).

What it changes in the analysis:

- **Land size → buildability.** The tool no longer guesses lot size from the
  legal description. ⚠️ The buildable threshold (`AR_DCAD_BUILDABLE_SQFT`,
  default 5,000 sq ft) is an **assumption, not a sourced zoning minimum** —
  every city sets its own by district. The raw square footage and the CAD
  zoning label are always shown so you can check it against the real rule.
- **Homestead/ag exemption → redemption period.** §34.21(g)(4) adopts the
  §11.13 definition, so the CAD record — not the PTAD class code — controls.
  The report flags every property where the two **disagree**, in both
  directions: vacant lots that are actually 2-year (the contiguous-lot
  homestead trap), and A1 houses with no homestead that are actually 180-day.
  ⚠️ The statute tests status as of the date the tax **suit** was filed; the
  bulk roll is current, so verify the exemption history before relying on it.
- **Current market value** alongside the frozen adjudged value, with a flag
  when they diverge by ≥1.5× either way. The adjudged value still drives the
  score so rankings stay comparable across runs.

If DCAD is unreachable, the layout changes, or an account is missing, the run
completes normally with those fields empty. Drop a CSV keyed on `account_nbr`
into `data/dcad/manual/` to fill in accounts the roll does not carry.

## Struck-off resale inventory

Property that draws no bid at the auction is **struck off** to the taxing units
and resold later by private or sealed bid — negotiated, not auctioned
(Tex. Tax Code §34.05). `--struck-off` ranks that pile by the thing that
matters most: whether the redemption clock has already run out.

It has usually run out. The §34.21 period runs from the date the *taxing
unit's* deed was filed, not the deed you will get, so on inventory that has sat
a year or more you buy with no redemption risk at all. §34.05(i) also lets the
units accept **less than the judgment amount**, so the posted figure is an
asking price rather than a floor — `so_offer_anchor` in the CSV is a
configurable opening-offer anchor (`AR_STRUCK_OFF_OFFER_RATIO`, default 40% of
current CAD value). ⚠️ That ratio is an assumption, not a rule; §34.05(i) sets
no floor at all.

⚠️ The feed carries the struck-off **date**, but the clock legally starts when
the taxing unit's **deed was filed**, some weeks later. Every deadline the tool
prints is therefore an *earliest* estimate — confirm the recorded deed date in
the county deed records before relying on an "EXPIRED" answer.

## Re-slicing a run

A full `run.py` takes twenty minutes because it fetches every detail record and
merges the DCAD roll. `tools/shortlist.py` re-reads `data/properties.csv` in a
second, so the buy-box screens can be argued with cheaply:

```powershell
python tools\shortlist.py                       # buildable vacant lots under the cap
python tools\shortlist.py --struck-off          # county resale inventory (§34.05)
python tools\shortlist.py --sale-date 2026-09-01
python tools\shortlist.py --cap 75000 --any-class
```

It marks each ZIP with the vacant-lot saturation finding from
[docs/LAND-MARKET.md](docs/LAND-MARKET.md) §3 — `*` scarce enough to resell,
`!` already saturated — and drops slivers and the disqualifying title flags
unless `--keep-flagged` is passed.

## Reading the research

`docs/PROPERTY-TYPES.md` (what to buy) and `docs/LAND-MARKET.md` (who buys it
back) are long and cross-referenced, and every claim in them carries a
provenance tag — statute text, official document, published statistic, asking
price, commentary, or unverified. Raw Markdown buries that distinction, which
is the most important thing on the page.

```powershell
& "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe" tools\render_docs.py
```

Renders both into one page at `data/field-guide.html` — contents rail, the
provenance tags as labelled chips with a key, and the verbatim statute quotes
set apart from the summary around them. Re-run it after editing either
document. `-o` writes somewhere else.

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

Screening tool, not legal/tax/investment advice. Adjudged values are frozen at
judgment date (the current CAD value is shown alongside); redemption periods
come from the CAD exemption record where one matched, but §34.21 tests status
as of the **suit-filing** date and the roll is current — verify the exemption
history; the buildable-size threshold is a configurable assumption, not a
sourced zoning minimum; the deed conveyed at a Texas tax sale is
**without warranty** and title insurance is generally unavailable until
redemption + limitations issues are resolved. Verify everything on the
checklist before bidding.
