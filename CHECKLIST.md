# Texas Tax-Sale Property Due-Diligence Checklist

This is the master checklist the tool applies to every property (the automated
items are computed in `auctionreview/analysis.py`; the rest are human tasks the
report links out to). Dallas County specifics are noted; the framework applies
to any Texas tax-foreclosure sale.

**Legend:** 🤖 automated by the tool · 👤 manual — do before bidding

---

## 1. Identify & locate

- 🤖 Situs address, city, ZIP, coordinates, school district (LGBS feed)
- 🤖 Legal description (short + long), CAD account number, PTAD class code
- 👤 Confirm the parcel on the DCAD map matches the legal description — tax-sale
  lists frequently carry wrong or approximate addresses
- 👤 Street View + physical drive-by: occupancy, condition, roof, boarded
  windows, fire damage, demolition notices, illegal dumping
- 🤖 Flag: **no situs address** (often unbuildable remnants / slivers)
- 🤖 DCAD land size (sq ft / acres) + zoning label, and a buildable-size signal
  for vacant lots — threshold is a configurable **assumption**, not a sourced
  district minimum; confirm the real minimum lot area with the city 👤

## 2. Valuation — "what is it worth if I end up with title?"

- 🤖 Adjudged/assessed value vs. minimum bid → **equity ratio** (the core screen)
- 🤖 Estimated quick-sale value (configurable discount for a no-warranty,
  no-title-insurance deed — default 65% of assessed)
- 🤖 Current DCAD market value pulled from the bulk appraisal roll and shown
  beside the frozen adjudged value; flagged when they diverge ≥1.5× either way
- 👤 Independent comps: NTREIS/MLS comparables, or RentCast/ATTOM AVM
- 🤖 Flag: **assessed value < $10k** (sliver / drainage strip / landlocked risk)
- 🤖 Flag: **judgment older than 3 years** (stale value, accrued taxes)

## 3. Economics — all-in cost & income

- 🤖 Minimum bid (judgment taxes + court costs + sale costs)
- 🤖 Estimated **post-judgment taxes** — these are NOT in the minimum bid and
  you take the property subject to them; get the exact payoff from the Dallas
  County Tax Office (dallasact.com) before sale day 👤
- 🤖 Quiet-title budget (default $4,500) — required for title insurance / a
  financed resale
- 🤖 Estimated flip margin: quick-sale value − all-in cost
- 🤖 Estimated monthly rent + gross yield (improved residential only; heuristic
  until a RentCast/MLS number replaces it)
- 👤 Insurance quote — vacant/tax-sale properties need specialty carriers
- 👤 If struck-off: resale offers below the judgment amount are negotiable with
  the taxing units (Dallas County Public Works Property Division, 214-653-6400).
  ⚠️ The county's resale FAQ makes lien research **the buyer's sole obligation**,
  and the conveyance is a **quitclaim deed** — see `docs/PROPERTY-TYPES.md` §12

## 4. Title & liens — what survives the sale?

The tax judgment wipes out only the liens of parties **named and served** in
the suit. Everything else survives.

- 👤 Read the actual judgment (Dallas County courts portal, cause number in the
  report): were all lienholders, heirs, and taxing units joined?
- 👤 County deed-records search on the owner (dallas.tx.publicsearch.us):
  - **Federal tax liens** — survive unless IRS noticed ≥25 days pre-sale; the
    U.S. also holds a **120-day redemption right** (26 U.S.C. §7425) 🤖 flagged
  - Abstracts of judgment, child-support liens
  - **Municipal liens**: code enforcement, mowing, demolition, utility — cities
    often do not join these and they survive 🤖 flagged
  - HOA liens & easements; condo super-lien exposure 🤖 flagged for condos
- 👤 Bankruptcy search (PACER) — an automatic stay can void the sale entirely
- 🤖 Flag: **undivided fractional interest** (you'd co-own with heirs; exit =
  partition suit)
- 🤖 Flag: **mobile/manufactured home** (may be personal property titled through
  TDHCA — may not convey, or may be gone when you arrive)
- 🤖 Flag: **mineral interest** (no surface rights; 2-year redemption)
- 🤖 Flag: **partial / metes-and-bounds tract** (survey needed, access risk)

## 5. Redemption — "likelihood of repayment" & waiting period

Tex. Tax Code §34.21:

| Property type at judgment | Redemption period | Premium owed to you |
|---|---|---|
| Residence homestead, ag-use land, mineral interest | **2 years** from deed recording | 25% yr 1 / 50% yr 2 |
| Everything else | **180 days** | 25% |

- 🤖 Redemption period taken from the **DCAD exemption record** (homestead /
  ag), falling back to class code + legal description when no CAD record
  matched; flagged whenever the CAD answer contradicts the class-code guess
- 👤 **Controlling fact**: exemption status as of the date the tax **suit was
  filed**. The tool reads the *current* roll, so confirm the exemption history
  with DCAD before relying on a 180-day period
- 🤖 Redemption likelihood score (improved residential + big equity cushion =
  likely redeemed; struck-off vacant slivers = almost never)
- 🤖 Redemption economics: redemption is a *good* outcome — statutory 25%/50%
  premium on your purchase price, often within months
- ⚠️ During the redemption window: you may take possession and collect rent
  (rents are yours and are not credited against redemption), but you cannot get
  title insurance, and only "reasonable" preservation costs are recoverable if
  redeemed — don't renovate during the window

## 6. Land use & environment

- 👤 FEMA flood zone (msc.fema.gov)
- 👤 City zoning + permitted use; replat/setback issues for odd lots
- 👤 Legal access — is the tract landlocked?
- 👤 Utilities available at the lot line (vacant land)
- 👤 Environmental red flags: former gas stations, dry cleaners, industrial use
  (Phase I risk on commercial)
- 👤 City demolition list / code-violation history (Dallas: 311 service records)

## 7. Occupancy & possession

- 👤 Occupied? Owner, tenant, or squatter?
- 🤖 Flagged when improved residential (likely occupied at sale)
- ⚠️ Possession after deed: demand in writing, then writ of possession under
  Tex. Tax Code §33.51 (the judgment usually orders it) — budget time and cost
- 👤 If tenanted: federal/state notice requirements before eviction

## 8. Auction mechanics (Dallas County)

- 👤 **§34.015 written statement** (bidder certificate showing no delinquent
  taxes owed in the county) from the Dallas County Tax Office — required to
  receive your deed; apply days in advance
- 👤 Register on **dallas.texas.sheriffsaleauctions.com** (online auctions,
  first Tuesday of the month, 9am–4pm CT) and attend the free training webinar
  (877-361-7325); fund the deposit before the deadline
- 👤 Payment is due same-day — have certified/wired funds arranged
- 👤 Record your deed immediately (starts the redemption clock)
- 👤 After recording: insure it, secure it, and calendar the redemption expiry

## 9. Exit plan (decide BEFORE bidding)

- [ ] **Flip after redemption/quiet title** — needs equity ratio ≥ 2× and a
      quiet-title budget
- [ ] **Rent through the redemption window** — improved property; rents are
      yours even if redeemed
- [ ] **Hold for redemption premium** — high-redemption-likelihood properties
      are effectively a 25%+ short-term note
- [ ] **Wholesale via quitclaim** — fastest exit, deepest discount
- [ ] Walk-away rule: set a max bid from the metrics and never chase
