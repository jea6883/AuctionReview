# Recommended integrations: APIs, tools, and MCP servers

What's wired in today, and what to add as the pipeline matures. Roughly in
order of value-per-dollar for a Dallas County tax-sale operation.

## Already integrated

| Source | What it gives | Cost |
|---|---|---|
| **LGBS tax-sale API** (`taxsales.lgbs.com/api/property_sales/`) | The entire sale calendar: minimum bids, adjudged values, cause numbers, judgment dates, legal descriptions, struck-off inventory, coordinates. Covers most large TX counties (Dallas, Tarrant, Collin, Harris…) | Free, undocumented but open JSON |
| **DCAD bulk appraisal roll** (`dallascad.org` → Data Products) | Land size, homestead + ag/open-space exemption status, current market value, year built / living area, owner of record — for every account in the county. Implemented in `auctionreview/dcad.py`. | Free, public download |

### DCAD, as actually implemented

**No scraping.** `dallascad.org/robots.txt` contains `Disallow:/Acct`, which
covers the per-account record pages, so the tool does not fetch them. The bulk
data products are used instead — one ~200 MB download per dataset per month,
which is both more polite and far more robust than 500 page fetches.

The download links live on `DataProducts.aspx` as
`ViewPDFs.aspx?type=3&id=<UNC path>`. They are **discovered by parsing that
page**, not hard-coded, because the filenames embed a year and certification
date that roll over annually. Note the hrefs carry the raw UNC path (spaces and
backslashes) and must be percent-encoded before use.

Two archives are merged, first-non-empty-field-wins:

- **`DCAD<yr>_CERTIFIED_<mmddyyyy>.zip`** — the only file with populated
  values. The in-progress roll carries `TOT_VAL = 0` for every account until
  certification, and its `PREV_MKT_VAL` is the value at each account's *own*
  last reappraisal year (2021–2026 in practice), so it is not a usable
  substitute.
- **`DCAD<yr>_CURRENT.zip`** — freshest ownership and land data, and it covers
  re-platted/split accounts the certified roll is missing. Coverage on the
  current inventory: certified 494/535, both merged **534/535**.

Tables used: `ACCOUNT_APPRL_YEAR` (values, SPTD code), `ACCOUNT_INFO` (owner,
legal), `LAND` (area + UOM, zoning, ag indicator), `RES_DETAIL` (year built,
living area), `ACCT_EXEMPT_VALUE` + `APPLIED_STD_EXEMPT` (exemptions).

⚠️ **Two data traps worth knowing:**

1. `ACCT_EXEMPT_VALUE` carries a row with `EXEMPTION_CD = 18`
   ("CHILD CARE FACILITY"), zero applied value, on ~94% of all accounts. It is
   a placeholder, not an exemption. Reading exemptions naively marks nearly
   every property as a child-care facility. Codes 18 and 19 (BPP) are dropped.
2. `LAND.AREA_UOM_DESC` is `UNASSIGNED` on ~24% of rows. The figure is often
   square feet but DCAD does not say so, and buildability rests entirely on
   this field — those accounts report land size as unknown rather than guess.

## High value, add next

1. **RentCast API** (rentcast.io) — property records, AVM value estimates, and
   **rent estimates** by address. Directly replaces the tool's rent/value
   heuristics (`RENTCAST_API_KEY` hook already exists in config). Free tier
   50 req/mo, ~$74/mo for 1,000. Best bang-for-buck AVM at this scale.
2. **DCAD GIS parcel shapefiles** (`GISDataProducts.aspx`, free) — the next
   step beyond land *area*: actual parcel geometry, dimensions, and
   `ParcelDimension.zip`. Would let the tool reason about frontage, depth, and
   landlocked/irregular geometry instead of a single square-footage number.
   Needs a shapefile reader, so it is not stdlib-only — hence deferred.
3. **Exemption history, not just current status** — §34.21 keys the redemption
   period to homestead/ag status *when the tax suit was filed*, which can be
   years before the current roll. DCAD publishes certified rolls back to 2022;
   loading the roll for the judgment year would turn today's "verify the
   exemption history" caveat into a hard answer. Highest-value next upgrade.
4. **Dallas County deed records** (dallas.tx.publicsearch.us) — automated
   owner-name search for surviving liens: federal tax liens, abstracts of
   judgment, municipal liens. This is the biggest remaining manual step.
5. **FEMA National Flood Hazard Layer API** (hazards.fema.gov, free) — flood
   zone by coordinates; the tool already carries lat/lon for every property.
   Easy win: auto-flag zone A/AE.
6. **US Census Geocoder + ACS** (free) — neighborhood context: median income,
   vacancy rates by tract. Cheap proxy for "is this block improving."

## MLS / comps

- **NTREIS (your Matrix login)** — best comp data available, but there is **no
  public API**, and automated scraping of Matrix violates the MLS terms of use
  (risking your license/subscriber access). Options:
  - Use Matrix manually for finalist properties (the report gives you the
    address list — checking 5–10 finalists by hand is fast);
  - Ask NTREIS for a **RESO Web API / data-license agreement** (they offer IDX
    and back-office feeds through approved vendors) — that makes programmatic
    comps legitimate;
  - Or use RentCast/ATTOM AVMs for screening and MLS only for finals.
  - ⚠️ Your Matrix credentials were shared in this chat — consider rotating
    the password; keep them only in `.env` (gitignored), never in code.
- **ATTOM Data API** — deeds, mortgages, foreclosure history, AVM, owner data
  nationwide. Pro-grade, ~$500+/mo. The upgrade path once volume justifies it.
- **Zillow/Redfin** — no public APIs; unofficial scrapers break often and
  violate ToS. Skip.

## Auction-day

- **RealAuction** (dallas.texas.sheriffsaleauctions.com) — Dallas's online
  auction platform. No public API; deposits and bidding are manual by design.
  The tool's job is to hand you a ranked shortlist + max-bid numbers.
- **Daily Commercial Record** — Dallas's legal-notice paper for sale postings;
  useful cross-check that a sale is actually going forward.

## MCP servers worth adding to Claude Code

| Server | Use here |
|---|---|
| **Playwright / Puppeteer MCP** (`@playwright/mcp`) | Drive a real browser for deed-record searches, courts-portal judgment pulls, and Street View screenshots. No longer needed for DCAD — the bulk roll covers it, and DCAD's robots.txt disallows the account pages anyway. |
| **Filesystem / SQLite MCP** | Move from JSON snapshots to a SQLite deal-history DB (bids seen, outcomes, your notes per property). |
| **Google Maps MCP** (community) | Geocoding, Street View static images embedded in reports, drive-time from your base to each property. |
| **Slack / email MCP or CLI** | Push the monthly "what changed" digest + top-10 list to your inbox automatically. |
| **PACER** (no MCP; CM/ECF fee API) | Bankruptcy check on finalist owners — manual is fine at low volume. |

## Autonomous operation

Two good options, pick one:

- **Claude Code scheduled agent** (`/schedule`) — a monthly cloud routine that
  runs the pipeline, reviews the diff, and emails/notifies you with the top
  candidates and any new risk flags. Richest option: the agent can also do the
  judgment-reading and lien-search legwork with a browser MCP.
- **Windows Task Scheduler** (fully local):
  ```powershell
  schtasks /Create /TN "AuctionReview" /SC MONTHLY /D 15 /ST 07:00 `
    /TR "\"%LOCALAPPDATA%\Programs\Python\Python312\python.exe\" C:\Users\18326\AuctionReview\run.py"
  ```
  Mid-month (the 15th) catches the next month's list as it posts; sales are the
  first Tuesday. `data/changes.txt` tells you what's new each run.
