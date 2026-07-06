# Recommended integrations: APIs, tools, and MCP servers

What's wired in today, and what to add as the pipeline matures. Roughly in
order of value-per-dollar for a Dallas County tax-sale operation.

## Already integrated

| Source | What it gives | Cost |
|---|---|---|
| **LGBS tax-sale API** (`taxsales.lgbs.com/api/property_sales/`) | The entire sale calendar: minimum bids, adjudged values, cause numbers, judgment dates, legal descriptions, struck-off inventory, coordinates. Covers most large TX counties (Dallas, Tarrant, Collin, Harris…) | Free, undocumented but open JSON |

## High value, add next

1. **RentCast API** (rentcast.io) — property records, AVM value estimates, and
   **rent estimates** by address. Directly replaces the tool's rent/value
   heuristics (`RENTCAST_API_KEY` hook already exists in config). Free tier
   50 req/mo, ~$74/mo for 1,000. Best bang-for-buck AVM at this scale.
2. **Dallas CAD (DCAD) data** — exemption status is the *legally controlling*
   fact for the 2-year vs 180-day redemption question, plus current market
   value, improvement sqft/year built, and owner name. No public API, but DCAD
   sells/publishes bulk data exports (dallascad.org → Data Products), and
   account pages are scrapeable for personal use. A monthly bulk import keyed
   on `account_nbr` would upgrade every metric in the report.
3. **Dallas County deed records** (dallas.tx.publicsearch.us) — automated
   owner-name search for surviving liens: federal tax liens, abstracts of
   judgment, municipal liens. This is the biggest remaining manual step.
4. **FEMA National Flood Hazard Layer API** (hazards.fema.gov, free) — flood
   zone by coordinates; the tool already carries lat/lon for every property.
   Easy win: auto-flag zone A/AE.
5. **US Census Geocoder + ACS** (free) — neighborhood context: median income,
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
| **Playwright / Puppeteer MCP** (`@playwright/mcp`) | Drive a real browser for DCAD record pulls, deed-record searches, and screenshot capture of Street View for the report. The workhorse for every "no API" source above. |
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
