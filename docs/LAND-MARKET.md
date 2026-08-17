# The exit: Dallas County vacant-lot resale market, mid-2025 → mid-2026

**Market research, not an appraisal and not investment advice.** Nothing here is
a valuation of any specific parcel. Texas does not publish sale prices (see §1),
so every price figure below is either an appraisal-district value, a published
aggregate statistic, or an *asking* price — each labeled as such. Get an
appraisal or a broker's opinion of value before you commit capital to a lot.

Companion to `PROPERTY-TYPES.md` (what to buy) and `CHECKLIST.md` (how to
diligence it). That document concluded your vacant-lot instinct is right. This
one answers the question it deferred: **once you own the lot, who buys it, for
how much, and how long do you wait?**

**How to read the citations.** Same legend as `PROPERTY-TYPES.md`:

- ✅ **verified against statute or ordinance text**
- 📄 **verified against an official government document or dataset** — City of
  Dallas, Dallas County, DCAD bulk data, TRERC
- 📊 **published aggregate market statistic** — TRERC, MetroTex/NTREIS
  aggregates, trade press citing a named research firm
- 🏷️ **asking price / portal estimate** — a list price or a portal's own model,
  **not** a sale price
- 💬 **industry or attorney commentary** — plausible, widely repeated, not
  primary
- ❓ **could not verify** — listed explicitly in §12

---

## 0. The short version

1. **You cannot get sold prices from any public source in Texas.** You can get
   them from your own NTREIS licence. The public layer in this document is
   scaffolding; **§10 tells you exactly what to export from Matrix** to make the
   price and days-on-market answers authoritative.
2. **The best public price benchmark is DCAD's own land schedule**, and you now
   have it locally. §4 computes median appraised land value per square foot for
   every relevant ZIP from the **2026 certified** DCAD bulk file already sitting
   in `data/dcad/`. 📄
3. **Buildability is the whole game, and roughly a quarter of the inventory
   fails it.** In the southern-sector ZIPs, **25.6%** of vacant single-family
   /duplex-zoned lots are smaller than their own zoning district's minimum lot
   area — 29.9% of R-7.5-zoned lots, 55.7% of duplex-zoned lots. 📄 Texas SB 15
   (2025) does **not** rescue them: it applies only to unplatted tracts of five
   acres or more. 📄
4. **A replat is a $3,735 city fee before you pay a surveyor**, and preliminary
   plat conditions can require you to build water, wastewater, paving and
   drainage before any permit issues. 📄 On a $20k lot that is deal-defining.
5. **Supply is enormous and concentrated exactly where the tax sale is.** Dallas
   has ~26,500 vacant land parcels, 62% of them in southern Dallas. 📊 In ZIP
   75203, one in three residential parcels is a vacant lot. 📄 You are not
   scarce. **Buy only where vacancy is low and the block is built out.**
6. **The buyer list is knowable and short.** The City publishes 34 named
   builders eligible to buy land-bank lots, plus four certified CHDOs. 📄 That is
   your call list. The adjacent owner is the other real buyer, and the City's own
   program prices adjacent-owner sales at DCAD value or below. 📄
7. **DFW land is soft, not falling.** ~110,000 vacant developed lots regionally,
   ≈32.5 months of supply; starts fell to ~41,000 in 2025 and are forecast flat
   to modestly up in 2026. 📊 TRERC forecasts 2026 mortgage rates at 5.0–5.6%. 📊
8. **Carrying a lot is cheap but not free**: 2.2267% combined 2025 tax rate in
   the City of Dallas 📄 — about **$1,559/yr** on a lot DCAD values at $70,000.
9. **Land sells 2–3× slower than houses** by industry rule of thumb 💬; statewide
   residential DOM was 64 days in May 2026 📊. Your MLS pull will give you the
   real land number for Dallas County. Plan on two to four quarters of marketing
   *after* the title clears, not weeks.

---

## 1. The measurement problem, and how this document handles it

Texas is a **non-disclosure state**: sale prices are not filed with the county
and are not public record. Deeds recite consideration as "ten dollars and other
good and valuable consideration." There is no county source for what a lot sold
for. This has three consequences you have to design around.

**Consequence 1 — the appraisal district is the best public price signal, and it
is honest about its method.** DCAD's stated goal is to "appraise all property
within Dallas County at market value as of January 1 of each year," and the
Residential Division is explicitly responsible for "residential zoned vacant
lots." Values are built by neighborhood and building class, targeted by
"neighborhood sales ratio analysis … comparing what homes have recently sold for
within a given neighborhood compared to DCAD's current appraised value," with the
goal "to appraise all property at 100% of market value." 📄
[DCAD Residential Property Valuation Process, rev. 04/2025 (PDF)](https://www.dallascad.org/ViewPDFs.aspx?type=1&id=%5C%5CDCAD.ORG%5CWEB%5CWEBDATA%5CWEBFORMS%5CFAQ%5CRES_PROP_VAL_PROCESS.PDF)

DCAD's land table carries an explicit **cost per unit of measure** and a
**market adjustment percentage** per land segment — i.e. a published land rate
per square foot by neighborhood. That is as close to a public price-per-foot as
Texas gets. **It is an assessment, not a sale price**, and it is a lagging,
mass-appraised number. Treat it as a *benchmark to bid against*, never as a
value opinion.

**Consequence 2 — asking prices are not sale prices, and for land the gap is
wide.** Land list prices in a slow market routinely sit above clearing prices for
quarters at a time, because unmotivated owners list land and leave it. Anything
sourced from Redfin/Zillow/Homes.com below is tagged 🏷️ and should be read as an
upper bound.

**Consequence 3 — your licence is the fix.** You hold NTREIS/Matrix access. A
licensee running a manual report export for their own analysis is ordinary
permitted use. Automated scraping by this tool is not, and remains off the table
(`docs/INTEGRATIONS.md`). **§10 is the export spec.** Once that file exists, the
pipeline can compute real closed price-per-square-foot by ZIP and retire the
heuristics in `analysis.py`.

---

## 2. What actually sells

There is no published study of which Dallas lots sell and which sit. What
follows is assembled from (a) the physical and legal attributes that the City's
own rules make dispositive, (b) DCAD's parcel-level geometry for the whole
county, and (c) the acquisition criteria the City's land bank publishes. **The
ranking of factors is my judgment; the underlying facts are sourced.**

### 2.1 The 90-day lot — profile

| Attribute | Sells fast | Sits | Why it matters |
|---|---|---|---|
| **Legal building site** | Platted lot, or a lot with a pre-1984 building permit | Unplatted remnant, metes-and-bounds tract, vacated alley strip | A plat "establishes a legal building site and is generally required before a building permit or certificate of occupancy can be issued" 📄 (§7.3) |
| **Size vs. district minimum** | ≥ district minimum (7,500 sf in R-7.5, 5,000 sf in R-5) | Below minimum | 25.6% of southern-sector SF/duplex-zoned vacant lots fail this 📄 (§7.1) |
| **Frontage** | ≥ 50 ft (median R-5 lot) / ≥ 60 ft (median R-7.5 lot) | < 40 ft (6–7% of stock) | Below-median frontage forces an odd house plan; sub-40 ft usually forces a replat or an assemblage |
| **Street** | Paved, city-maintained, curb, existing water/sewer in the street | Gravel/unimproved frontage, no main in the street | Preliminary plat conditions "MAY REQUIRE ME TO PROVIDE AND CONSTRUCT ADEQUATE WATER, WASTEWATER, FIRE SUPRESSION, ACCESS, PAVING AND DRAINAGE IMPROVEMENTS" 📄 |
| **Block context** | Built-out block, houses on both sides, ≤5% ZIP vacancy | Block with 4+ vacant lots, ≥17% ZIP vacancy | Substitute supply; the builder buys the cheapest of twenty identical lots (§3) |
| **Corner vs interior** | Interior, mid-block | Corner | Corners in Dallas carry a second front-yard setback and visibility-triangle constraints; on a small lot that removes buildable envelope |
| **Flood** | Zone X | Zone A/AE, floodway, escarpment | Floodway = unbuildable; AE = fill/elevation cost. Check msc.fema.gov per `CHECKLIST.md` §6 |
| **Shape** | Rectangle | Pie, flag, split by creek, landlocked | Setbacks eat irregular lots disproportionately |
| **Title** | Redemption + §33.54 run, quiet title done | Inside the window | Financed buyers cannot close without an owner's policy (`PROPERTY-TYPES.md` §1.5) |

**The honest summary of a 90-day lot:** a platted, rectangular, ≥7,500 sf,
≥50 ft-frontage interior lot on a paved street with water and sewer in front of
it, in a Zone X block that is otherwise fully built out, with clear title. Very
few tax-sale lots are all nine of those things. **Screening for all nine is the
job.**

### 2.2 The categories that do not sell at any price

- **Remnants and slivers.** Sub-2,500 sf parcels, drainage strips, alley
  remainders. The current list contains one (§11). Tex. Tax Code
  **§34.0101** exists precisely because the legislature knew these are
  auction-unsellable — it lets a taxing unit private-sale a small or flood-prone
  parcel to an abutting owner. ✅
  [TC §34.0101](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.0101)
  **If a lot qualifies under §34.0101, that is the county telling you the only
  buyer is the neighbor.**
- **Landlocked interior parcels.** No frontage, no permit, no plat.
- **Industrial-zoned "vacant lots."** Four of the fifteen vacant parcels on the
  current list are zoned Light/Heavy Industrial or Industrial Research 📄 — those
  are not residential infill lots and carry Phase I exposure
  (`PROPERTY-TYPES.md` §6).

---

## 3. Where — submarket by submarket

### 3.1 Two hard supply facts

**Fact 1.** Dallas has "over 26,500 vacant land parcels," and "approximately 62%"
are in southern Dallas, concentrated south of I-30. 📊
[Dallas Morning News via NBC 5, "Vacant lots plague southern Dallas as builders
balk at infrastructure costs," 21 Jul 2026](https://www.nbcdfw.com/news/local/dallas-morning-news/vacant-lots-plague-southern-dallas-as-builders-balk-at-infrastructure-costs/4052208/)

**Fact 2 — computed from DCAD 2026 certified bulk data.** Ratio of vacant
single-family lot accounts (SPTD `C11`) to single-family residence accounts
(`A11`) by ZIP. This is a direct measure of how much substitute supply a buyer
of *your* lot has. 📄
Source: `data/dcad/DCAD2026_CERTIFIED_07232026.zip`, tables `LAND.CSV` +
`ACCOUNT_INFO.CSV`, certified 23 Jul 2026, computed 17 Aug 2026.

| ZIP | Area | Vacant SF lots | SF houses | **Vacancy** | Read |
|---|---|---:|---:|---:|---|
| 75203 | Oak Cliff / Tenth St / Cedar Crest | 1,290 | 2,522 | **33.8%** | Saturated |
| 75210 | South Dallas / Fair Park | 573 | 1,820 | **23.9%** | Saturated |
| 75215 | South Dallas / Forest Ave | 1,252 | 4,410 | **22.1%** | Saturated |
| 75212 | West Dallas | 1,259 | 5,957 | 17.4% | Heavy supply, but strongest price (§4) |
| 75253 | Pleasant Grove far SE | 693 | 3,290 | 17.4% | Heavy supply, weakest price |
| 75159 | Seagoville | 810 | 4,426 | 15.5% | Heavy supply, exurban |
| 75223 | East Dallas / Jubilee Park | 386 | 3,185 | 10.8% | Moderate |
| 75050 | Grand Prairie (Dallas Co.) | 641 | 5,536 | 10.4% | Moderate |
| 75241 | Highland Hills / Singing Hills | 947 | 8,468 | 10.1% | Moderate |
| 75172 | Wilmer | 95 | 949 | 9.1% | Thin market either way |
| 75237 | Red Bird | 117 | 1,308 | 8.2% | Moderate |
| 75146 | Lancaster | 475 | 5,744 | 7.6% | Tight |
| 75216 | South Oak Cliff | 1,190 | 14,710 | **7.5%** | Big absolute count, tight ratio |
| 75051 | Grand Prairie | 493 | 6,939 | 6.6% | Tight |
| 75134 | Lancaster / Wilmer corridor | 382 | 5,500 | 6.5% | Tight |
| 75236 | Mountain Creek | 151 | 2,408 | 5.9% | Tight |
| 75217 | Pleasant Grove | 1,114 | 18,284 | **5.7%** | Big count, tight ratio |
| 75208 | North Oak Cliff / Bishop Arts | 266 | 5,981 | **4.3%** | Tight + expensive |
| 75211 | Cockrell Hill / West Oak Cliff | 518 | 12,271 | 4.1% | Tight |
| 75233 | Wynnewood | 90 | 2,756 | 3.2% | Tight |
| 75232 | Red Bird / Kiestwood | 253 | 7,839 | 3.1% | Tight |
| 75115 | DeSoto | 444 | 14,676 | 2.9% | Tight |
| 75227 | Pleasant Grove / Buckner Terrace | 308 | 11,709 | **2.6%** | **Tightest on the list** |
| 75224 | Oak Cliff / Beckley | 109 | 6,654 | **1.6%** | Tightest overall |

**This table is the most decision-relevant thing in the document.** The
southern-sector ZIPs are not one market. 75203/75210/75215 have one vacant lot
for every three to four houses — a builder there has hundreds of substitutes and
no reason to pay you. 75227, 75224, 75211, 75232 and 75233 are *built-out*
neighborhoods where a vacant lot is genuinely unusual.

### 3.2 Where redevelopment money is actually going

- **The City's own land-bank pipeline is concentrated in the same four council
  districts as the tax-sale inventory.** Of 390 parcels on the FY 2025-26
  eligible list: **CD 5 (Pleasant Grove) 109, CD 7 (South Dallas / Fair Park /
  Frazier) 94, CD 4 (South Oak Cliff) 42, CD 8 (far south / southeast) 35** —
  70% of the list in four districts. 📄
  [Urban Land Bank Demonstration Program Plan FY 2025-26, Attachment C](https://dallascityhall.com/departments/building-services/real-estate/DCH%20Documents/Land%20Bank/Urban%20Land%20Bank%20Demonstration%20Program%20Plan%20Fiscal%20Year%202025-2026%20(01022026%20kl)(REV%202.3.2026).pdf)
  Street clusters are visible in the list: **Tune Ave, Sunbeam Ave, Fetchet St,
  Jabez Ave, Joel Ave, Duke Ave, Ellington St** (Pleasant Grove, CD 5) and
  **Frank St, Hancock St, Spence St, Copeland Ave, Penelope St, Elsie Faye
  Heggins St** (South Dallas, CD 7).
  ⚠️ **Read that two ways.** It confirms institutional interest in those
  streets — and it means the City intends to acquire those exact parcels by
  private sale under LGC ch. 379C, taking them out of the auction you are
  bidding at.
- **North Oak Cliff (75208) is the one southern-sector ZIP with genuinely strong
  private redevelopment pricing** — DCAD median land value $29.91/sf, roughly
  double 75203 and 3.5× 75216 (§4). It is also the ZIP with almost no tax-sale
  inventory.
- **Fair Park (75210/75215)** has a public catalyst — a community park at Fair
  Park set to break ground in 2026 🏷️/💬 — but it also has the county's worst
  vacancy ratios. A catalyst does not absorb 1,800 vacant lots.

### 3.3 Cross-reference against the tax-sale inventory

From the larger snapshot of this feed pulled 16 Aug 2026 (532 properties, 390 of
them vacant lots), the vacant-lot inventory concentrated in: **75216 (62),
Seagoville 75159 (30), 75241 (24), 75203 (24), 75215 (23), Lancaster 75146 (21),
Lancaster 75134 (21), 75210 (18), 75217 (16), 75212 (13), 75227 (10)**. 📄

Overlay that on §3.1 and the picture is stark: **the four ZIPs with the most
tax-sale lots (75216, 75203, 75215, 75241) include the three most saturated ZIPs
in the county.** The inventory is heaviest exactly where the exit is worst. That
is not a coincidence — lots go delinquent because nobody wants them.

---

## 4. Price

### 4.1 The public benchmark — DCAD 2026 certified land values

Computed from `data/dcad/DCAD2026_CERTIFIED_07232026.zip` (`LAND.CSV` joined to
`ACCOUNT_INFO.CSV`), certified **23 Jul 2026**, appraisal date **1 Jan 2026**.
Filter: SPTD code **C11** (SFR — vacant lots/tracts), area 1,000–25,000 sf,
land value > $1,000. Computed 17 Aug 2026. 📄

**These are appraised values, not sale prices.** DCAD's stated target is 100% of
market value; it is a mass-appraisal estimate and individual parcels carry
±wide error. Use it to bid against, and replace it with your MLS closed comps
(§10).

| ZIP | Area | n | p25 $/sf | **median $/sf** | p75 $/sf | median lot value | median sf |
|---|---|---:|---:|---:|---:|---:|---:|
| 75208 | N Oak Cliff / Bishop Arts | 194 | 18.75 | **29.91** | 40.00 | $200,000 | 7,276 |
| 75212 | West Dallas | 1,041 | 10.41 | **16.72** | 25.00 | $110,000 | 6,277 |
| 75203 | Oak Cliff / Tenth St | 1,178 | 11.87 | **14.08** | 21.15 | $85,000 | 5,702 |
| 75223 | East Dallas / Jubilee | 362 | 11.20 | **14.00** | 14.00 | $65,765 | 5,294 |
| 75210 | Fair Park | 560 | 10.00 | **10.00** | 10.00 | $56,160 | 5,842 |
| 75215 | South Dallas | 1,175 | 9.00 | **10.00** | 10.00 | $51,010 | 5,500 |
| 75216 | South Oak Cliff | 943 | 6.59 | **8.85** | 11.32 | $80,000 | 7,746 |
| 75224 | Oak Cliff / Beckley | 70 | 5.26 | **8.42** | 11.09 | $70,000 | 8,782 |
| 75241 | Highland Hills | 681 | 4.49 | **7.02** | 9.63 | $63,000 | 7,685 |
| 75227 | Buckner Terrace / Pl. Grove | 159 | 5.06 | **6.75** | 8.32 | $65,000 | 8,919 |
| 75211 | West Oak Cliff | 325 | 5.00 | **6.69** | 11.24 | $75,000 | 8,819 |
| 75232 | Red Bird | 151 | 6.37 | **6.50** | 7.27 | $70,000 | 10,500 |
| 75236 | Mountain Creek | 66 | 5.33 | **5.75** | 8.00 | $84,988 | 14,092 |
| 75217 | Pleasant Grove | 676 | 3.93 | **5.36** | 7.50 | $62,500 | 10,683 |
| 75233 | Wynnewood | 71 | 5.00 | **5.00** | 5.65 | $48,720 | 9,583 |
| 75253 | Pleasant Grove SE | 307 | 3.00 | **4.84** | 6.43 | $45,000 | 10,247 |
| 75237 | Red Bird south | 54 | 0.75 | **0.98** | 2.05 | $17,916 | 19,254 |

Other Dallas County cities on the tax-sale list:

| City / ZIP | n | p25 $/sf | **median $/sf** | p75 $/sf | median lot value | median sf |
|---|---:|---:|---:|---:|---:|---:|
| Mesquite 75149 | 91 | 5.81 | **8.25** | 8.75 | $80,000 | 9,538 |
| Grand Prairie 75051 | 149 | 4.00 | **7.60** | 11.43 | $65,000 | 8,028 |
| Seagoville 75159 | 133 | 3.92 | **6.32** | 7.11 | $70,000 | 11,250 |
| Wilmer 75172 | 51 | 4.13 | **6.00** | 6.66 | $50,000 | 10,000 |
| Duncanville 75116 | 85 | 3.37 | **5.25** | 20.16 | $42,870 | 10,890 |
| Balch Springs 75180 | 166 | 3.47 | **5.00** | 6.31 | $60,000 | 10,956 |
| Duncanville 75137 | 31 | 3.82 | **5.00** | 5.81 | $45,000 | 8,886 |
| Grand Prairie 75050 | 225 | 3.00 | **4.50** | 6.00 | $37,179 | 8,211 |
| Lancaster 75134 | 153 | 3.18 | **4.00** | 5.50 | $65,000 | 15,319 |
| Lancaster 75146 | 191 | 2.38 | **3.94** | 5.50 | $48,000 | 13,600 |
| DeSoto 75115 | 92 | 1.59 | **3.82** | 6.00 | $52,894 | 17,506 |
| Hutchins 75141 | 48 | 3.43 | **3.57** | 6.11 | $43,125 | 9,638 |

Reference points at the top of the county, same method: **75206 $60.00/sf,
75204 $60.00/sf, 75219 $59.12/sf, 75209 $54.72/sf, 75214 $45.25/sf**. 📄 Highland
Park and University Park run $180–$225/sf. That is the ceiling of the county and
it has nothing to do with your inventory.

**How to use this table.** Divide your maximum bid by the lot's square footage
and compare to the ZIP median. A bid at **25–35% of DCAD land value** leaves room
for post-judgment taxes, a year of carry, a quiet-title budget, and a cash-buyer
discount. A bid at 70%+ of DCAD value has no margin at all.

### 4.2 Asking prices — for sanity-checking only

Portal medians for southern Dallas land listings run far above the DCAD land
values above: **Oak Cliff ~$315K median list price across ~130 land listings;
Fair Park ~$285K across 3 listings.** 🏷️
[Redfin — Oak Cliff land](https://www.redfin.com/neighborhood/49795/TX/Dallas/Oak-Cliff/land) /
[Redfin — Fair Park land](https://www.redfin.com/neighborhood/765024/TX/Dallas/Fair-Park/land),
Aug 2026 — ⚠️ **these two figures came from search-result summaries; Redfin
returns HTTP 403 to automated retrieval, so I did not read the pages directly.**
❓ They are list prices on a mixed-use, mixed-size inventory including commercial
and multi-acre tracts, and are **not** comparable to a 6,000 sf residential infill
lot. Do not underwrite against them. They are here so you recognise the number
when a seller quotes it at you.

### 4.3 The tax-deed title discount

**I could not find a sourced number for this, and I will not invent one.** ❓

What is verifiable:

- Until the redemption period **and** the §33.54 limitations period have run,
  underwriters generally will not insure, and most want a quiet-title judgment
  (`PROPERTY-TYPES.md` §1.5, itself 💬 — Dallas County says only that
  "underwriting practices vary from one company to the next"). 📄
- Without an owner's policy a lender will not fund a loan policy, so **a financed
  buyer cannot close.** Your pool is cash-only until title is insurable. ✅
- Quiet-title cost commentary clusters around **$3,000–$5,000** and 6+ months. 💬
  ([LienSuite](https://liensuite.com/blog/quiet-title-action-texas-cost-timeline),
  [Tax Title Services](https://www.taxtitleservices.com/quiet-title-action-texas))
  The repo's default of $4,500 sits inside that band.

**Measure the discount yourself.** Your Matrix export (§10) carries the financing
type of each closed sale. Segment closed land sales in your target ZIPs into
**cash** and **conventional/other financed**, normalise to $/sf, and the
difference *is* your cash discount for that submarket — a real number for your
market, from your own data, rather than a repeated internet figure. That single
calculation is worth more than everything in this section.

---

## 5. Time on market

### 5.1 What is published

| Metric | Value | Date | Source |
|---|---|---|---|
| Texas residential average DOM | **64 days**, 4 days longer YoY | May 2026 data | 📊 [TRERC Texas Housing Insight, 23 Jul 2026](https://trerc.tamu.edu/reports/texas-housing-insight-july-2026/) |
| Texas months of inventory | 5.3 months; 150,300 active listings | May 2026 | 📊 same |
| Texas median price | $340,000, flat YoY | May 2026 | 📊 same |
| DFW metro median price / supply | $400,000; 4.4 months supply | May 2026 | 📊 MetroTex/NTREIS via [DFW Agent Magazine](https://dfwagentmagazine.com/2026/02/16/metrotex-housing-report-jan-2026/) and [MetroTex market reports](https://www.mymetrotex.com/market-reports/) |
| **Vacant land vs. houses** | land runs **2–3× longer** than comparable residential | 2026 | 💬 industry rule of thumb, [Landmodo](https://www.landmodo.com/blog/933/how-long-does-it-take-to-sell-land-what-sellers-need-to-know-in-2026) — **not a Texas statistic** |

**There is no published days-on-market figure for vacant land in Dallas County.**
❓ TRERC's Dallas County housing-activity tool covers homes, not land. MetroTex's
monthly reports are residential. Applying the 2–3× rule of thumb to the Texas
64-day residential figure gives a **128–192 day** planning assumption — that is
arithmetic on a rule of thumb, not data, and you should say so out loud if anyone
asks you where it came from.

### 5.2 Get the real number

**This is a two-minute question for your MLS.** In Matrix, Land property type,
Dallas County, status Closed, close date last 24 months: pull **DOM** and
**CDOM** and take the median by ZIP and by lot-size band. CDOM matters more than
DOM here — land gets relisted, and DOM resets on relist while CDOM does not.
Expect the CDOM/DOM gap to be much wider for land than for houses. §10 has the
full spec.

### 5.3 The timeline that actually binds you

Marketing time is not your constraint; **title is**. For a non-homestead vacant
lot: 180-day redemption + the 1-year §33.54 bar, both running from the date your
deed is *recorded*, concurrently → **~12 months before a title company will
engage**, plus quiet-title time if the underwriter demands it
(`PROPERTY-TYPES.md` §3). Add 4–6 months of land marketing on top and the
realistic capital cycle on an auction lot is **16–20 months**. A struck-off lot
whose redemption ran years ago compresses that to marketing time alone — which is
the single strongest argument for the struck-off pile.

---

## 6. Who the buyers are

Ranked by how real they are for a single tax-deed lot.

### 6.1 The adjacent owner — usually your best buyer

The neighbour who wants a side yard, a garage, or to stop mowing someone else's
weeds is the highest-probability buyer of a marginal lot, needs no title
insurance, pays cash, and closes on a special warranty deed. The legislature and
the City both behave as if this is true:

- **TC §34.0101** lets a taxing unit sell certain small or flood-prone parcels
  to an abutting owner at private sale, bypassing the auction entirely. ✅
- **The City's land bank prices adjacent-owner sales at "the lesser of fair
  market value (Dallas Central Appraisal District) or the sales price in the
  Annual Plan"** — with conditions: the buyer must own the immediately adjacent
  parcel, hold a **valid homestead exemption** on it, have no delinquent taxes or
  City debts, no health-and-safety violations in three years, agree to maintain
  the parcel for three years subject to reverter, and **may not sell or transfer
  for three years**. 📄 (Land Bank Plan FY 2025-26, "Sale to Eligible Adjacent
  Property Owners")

⚠️ **That last rule sets your competition's price.** If your neighbour-buyer can
get a City lot at DCAD value with a 3-year covenant, your price ceiling is DCAD
value minus the value of not having the covenant. **This is the single most
useful pricing constraint in this document.**

### 6.2 Named infill builders — the City publishes the list

Attachment D of the FY 2025-26 Land Bank Plan lists **34 developers eligible to
purchase land-bank lots**. 📄 These are, by definition, entities that build
single-family infill in southern Dallas and are actively hunting lots:

> Builders of Hope CDC · Confia Homes · **Dallas Area Habitat for Humanity** ·
> Marcer Construction · Hedgestone Investments · Black Island · Affluency Homes ·
> Beharry Homes · Titan and Associates · Oland Living · Masa Design Build ·
> Texas Heavenly Homes · Covenant Homes Construction & Renovation · Andrews
> Development & Holdings · Fair Park Central · Muleshoe Properties · **Camden
> Homes** · KH Solutions · Citybuild CDC · SG Provision · BJT Homes · BC
> Workshop · KAH Holdings · Southfair CDC · Mill City NA · Texas Community
> Builders · Notre Dame Place · Invest in South Dallas · The Golden Seeds
> Foundation · New Vision Properties and Land · AE Equity Group · 265 Homes ·
> Open Mindframe Ventures · FOCIS

**Action: this is your call list.** Before you bid on a lot, call three of them
and ask what they pay per foot on that block and what they require. A builder who
says "I won't touch anything under 50 feet of frontage on that street" has just
priced your lot for you at zero cost.

**Certified CHDOs with a statutory right of first refusal on land-bank lots** —
also active buyers/builders: **Notre Dame Place**, **Builders of Hope**
(2215 Canada Dr, Dallas 75212), **Brompton Community Development Corporation**,
**Southfair CDC** (2821 South Blvd, Dallas 75215). 📄

To exercise that right of first refusal a CHDO must have "built at least three
single-family homes or duplexes … within the two years preceding" and have built
or rehabbed "within one-half mile of the offered parcel." 📄 **That is a published
screen for genuine local building activity** — if a CHDO can satisfy the
half-mile test on your block, real construction is happening there.

### 6.3 The City / land bank — a competitor for supply, not a buyer of your lot

The Dallas Housing Acquisition and Development Corporation (DHADC) operates under
the **Texas Urban Land Bank Demonstration Act, LGC ch. 379C**, and acquires
tax-foreclosed lots **by private sale from the foreclosure officer** — i.e. before
or instead of the public auction. 📄 A parcel is eligible for sale to DHADC if:

1. "The market value of the property as specified in the judgment of foreclosure
   must be **less than the total amount due under the judgment**";
2. it is not improved with a habitable (or occupied uninhabitable) building; and
3. it "must have **delinquent taxes on the property for a total of at least five
   years** as reported by Dallas County." 📄

DHADC "anticipates that it will refer up to **25 properties per month** for tax
foreclosure … the annual number of referred parcels will not likely exceed **150
parcels** due to funding constraints." 📄

⚠️ **Three consequences for you.** (a) Criterion 1 is *exactly* the profile of the
struck-off pile — underwater lots. The City has first claim on the best of them.
(b) DHADC sells **only** to Qualified Participating Developers, Qualified
Organizations, commercial developers with an approved plan, or eligible adjacent
owners — **not to you, and it will not buy your lot.** 📄 (c) It nevertheless
tells you where the City thinks development is viable, which is signal.

Land-bank disposition terms, for context on what your buyer's alternative looks
like: parcels "initially offered at fair market value (Dallas Central Appraisal
District)," with discounts only "if underwriting demonstrates they are necessary
for a viable sale to an income-qualified buyer"; deed restrictions requiring
sale to low-income households with 5-year occupancy; **at least 25% of properties
deed-restricted to ≤60% AMI and not more than 30% to >80% AMI**; a right of
reverter if the developer does not apply for a construction permit within **six
months** and close construction financing within **three years**. 📄

### 6.4 Who is *not* a buyer

- **Dallas Housing Finance Corporation (DHFC)** — created 1984; issues
  tax-exempt mortgage revenue bonds and provides gap financing/soft loans for
  multifamily and for-sale single-family developments. It **finances**; it does
  not acquire lots. 📄
  [City of Dallas OED — DHFC](https://www.dallasecodev.org/257/Dallas-Housing-Finance-Corporation)
- **Dallas Public Facility Corporation (DPFC)** — created 2020 under LGC ch. 303
  for mixed-income *multifamily* via ground-lease structures. Not a lot buyer. 📄
  [City of Dallas — DPFC](https://dallascityhall.com/government/Boards-and-Commissions/Dallas-Public-Facility-Corporation/Pages/default.aspx)
- **Retail owner-occupant buyers.** They need financing; financing needs title
  insurance. Not available to you until the §33.54 clock runs.

### 6.5 Habitat

**Dallas Area Habitat for Humanity is on the City's qualified-developer list** 📄
and publicly describes building on vacant land and "strategic infill housing."
It serves households up to **120% AMI** ($145,320 for a family of four). 🏷️/💬
[dallasareahabitat.org](https://dallasareahabitat.org/homes-and-neighborhoods/)
**I could not find published lot-acquisition criteria** (minimum size, target
ZIPs, price paid). ❓ Call their real-estate department and ask directly — a
standing "what do you pay for a 6,000 sf lot in 75216" answer is worth having
before you bid.

---

## 7. Buildability — the rules that kill a lot

### 7.1 Minimum lot area, width, setbacks

Verbatim from the City's own zoning-standards table 📄
[City of Dallas, Chapter 51A Zoning District Standards (PDF)](https://dallascityhall.com/departments/sustainabledevelopment/planning/DCH%20Documents/ZoningDistrictStandards.pdf).
Dallas states single-family standards as a **density** (one dwelling unit per X
sq ft), which functions as the minimum lot area; the schedule itself is
Dallas Development Code §51A-4.404 / §51A-4.410.

| District | Front setback | Side/rear | Density = min lot area | Height | Lot coverage |
|---|---|---|---|---|---|
| A(A) Agricultural | 50′ | 20′/50′ | 1 DU / 3 acres | 24′ | 10% |
| R-1ac(A) | 40′ | 10′ | 1 DU / 1 acre | 36′ | 40% |
| R-1/2ac(A) | 40′ | 10′ | 1 DU / ½ acre | 36′ | 40% |
| R-16(A) | 35′ | 10′ | 1 DU / 16,000 sf | 30′ | 40% |
| R-13(A) | 30′ | 8′ | 1 DU / 13,000 sf | 30′ | 40% |
| R-10(A) | 30′ | 6′ | 1 DU / 10,000 sf | 30′ | 45% |
| **R-7.5(A)** | **25′** | **5′** | **1 DU / 7,500 sf** | 30′ | 45% |
| **R-5(A)** | **20′** | **5′** | **1 DU / 5,000 sf** | 30′ | 45% |
| D(A) Duplex | 25′ | 5′ | 1 DU / 3,000 sf; **min lot 6,000 sf** | 36′ | 60% |
| TH-1/2/3(A) Townhouse | 0′ | 0′ | 6 / 9 / 12 DU per acre; **min lot 2,000 sf** | 36′ | 60% |
| CH Clustered Housing | 0′ | 0′ | 18 DU/acre | 36′ | 60% |
| MF-1(A) | 15′ | 15′ | **min lot 3,000 sf** | 36′ | 60% |
| MF-2(A) | 15′ | 15′ | **min lot 1,000 sf** | 36′ | 60% |
| MH(A) Mobile Home | 20′ | 10′ | 1 DU / 4,000 sf | 24′ | 20% |

**How the inventory measures up.** From DCAD 2026 certified `LAND.CSV`, all C11
vacant SFR lots in the 17 southern-sector Dallas ZIPs (n = 5,023 in
single-family/duplex districts): 📄

| Zoning | n | Below district minimum | % | Median frontage | % under 40 ft |
|---|---:|---:|---:|---:|---:|
| R-7.5 (7,500 sf) | 2,923 | 874 | **29.9%** | 60 ft | 6.5% |
| R-5 (5,000 sf) | 1,678 | 279 | **16.6%** | 50 ft | 5.8% |
| R-10 (10,000 sf) | 232 | 31 | 13.4% | 94 ft | 7.7% |
| D(A) Duplex (6,000 sf) | 185 | 103 | **55.7%** | 49 ft | 11.9% |
| **All SF/duplex-zoned** | **5,023** | **1,287** | **25.6%** | — | — |

Median vacant lot in these ZIPs: **7,250 sf**. Zoning mix: R-7.5 (3,065),
Planned Development District (2,708), R-5 (1,803), R-10 (261), Duplex (185),
plus ~560 in commercial/industrial districts. 📄

⚠️ **PD zoning is the second-biggest trap after size.** 2,708 of these lots — more
than a third — sit in Planned Development Districts, where "the area requirements
in a planned development district are controlled by the planned development
district regulations," not the table above. 📄 You cannot know what a PD lot
requires without reading that PD's ordinance. **Budget an hour per PD lot or skip
them.**

### 7.2 Texas SB 15 (2025) does NOT save a substandard platted lot

SB 15 allows subdivision into lots as small as 3,000 sf and strips setback,
parking, open-space, bulk and height regulation on lots ≤4,000 sf — **but only
where the land "includes at least five acres" and "has no recorded plat (i.e.
unplatted land)."** Effective for applications on or after 1 Sep 2025. 📄
[City of Dallas SB 15 Information Sheet, 8 Sep 2025 (PDF)](https://dallascityhall.com/departments/pnv/Documents/AH%20Memos/SB%2015%20Public%20Info%20Sheet.pdf)

Every tax-sale lot you are looking at is a **single platted lot far under five
acres**. SB 15 gives it nothing. It does preempt PD conditions and City-approved
public deed restrictions for qualifying tracts, and it does not override private
deed restrictions or HOA covenants. 📄 Useful context for the market; irrelevant
to your parcels.

### 7.3 Platting, replat triggers, and the "legal building site" test

From the City's own platting guidelines 📄
[PLATTING — City of Dallas, Guidelines for Submission & Processing, 12/2024 (PDF)](https://dallascityhall.com/departments/sustainabledevelopment/DCH%20documents/PLAT%20GUIDELINES%2012-2024.pdf):

> "A plat … **establishes a legal building site and is generally required before
> a building permit or certificate of occupancy can be issued.**
>
> A plat is **not** the same as a 'tax plat' created by a deed for ownership and
> tax appraisal purposes, **unless such a lot was created and remained in the
> same configuration (regardless of ownership) since September 11, 1929** or
> before annexation or consolidation.
>
> Among other exceptions and conditions, an existing lot or parcel **may be
> considered a building site if building permits for structures located on the
> property were issued before August 1, 1984.**"

**This is the single most actionable buildability test in the document.** A
tax-sale lot whose house was demolished, but which had a building permit before
1 Aug 1984, is likely already a legal building site and needs no plat. A lot
carved out by deed in 1996 is not, and needs one. Confirm at the **Survey Records
Vault, Room 314, Oak Cliff Municipal Center**, or the County Records Building at
500 Elm St. 📄

**Platting is required** to create a building site (§51A-4.601), to subdivide, to
combine two or more lots into one, to develop inconsistently with an existing
plat, to incorporate vacated/abandoned property, to correct a plat error, with a
PD development plan where the property is unplatted or a different lot pattern is
proposed, and to establish a shared access development (§51A-4.411). 📄
A **residential replat requires a public hearing** at the City Plan Commission. 📄

**What a plat costs, from the City's published fee schedule** 📄:

| Item | Fee |
|---|---|
| Minor plat — lot ≤3 acres, SF/duplex/TH districts | **$2,895** |
| Minor plat — final fee | **$840** |
| Major plat — preliminary, <20 lots, none >3 acres | $3,963 |
| Major plat — final, <20 lots, none >3 acres | $6,238 |
| Technology fee, per application | $15 |
| Licensed surveyor (RPLS) | not a City fee ❓ — get quotes |

**≈ $3,750 in City fees alone** to make one substandard or unplatted lot into a
legal building site, before a surveyor, before engineering. On a lot with a
$20,000 minimum bid that is ~19% of your basis.

### 7.4 Infrastructure — the clause that ends deals

Straight from the plat application affidavit the owner must sign 📄:

> "I UNDERSTAND THAT THE PRELIMINARY PLAT APPROVAL CONDITIONS **MAY REQUIRE ME TO
> PROVIDE AND CONSTRUCT ADEQUATE WATER, WASTEWATER, FIRE SUPRESSION, ACCESS,
> PAVING AND DRAINAGE IMPROVEMENTS** TO SAFELY SERVE THE PROPERTY. Furthermore, I
> understand that **I will not be able to obtain a Building Permit or a
> Certificate of Occupancy until these improvements are complete and accepted by
> the City.** I understand that a **surety in the form of a bond or cash deposit**
> will be required by the City to release a Final Plat for recording prior to the
> acceptance of any required improvements."

This is the mechanism behind the Dallas Morning News finding that infrastructure
costs are what keep southern Dallas lots vacant. 📊 **Before you bid on any lot
that will need a plat, stand in front of it and confirm there is a paved,
city-maintained street with a water main and a sanitary sewer in it.** If there
is not, the lot's problem is not price.

I could not source a City of Dallas cost figure for a water/wastewater main
extension or a paving escrow. ❓ Dallas Water Utilities and Development Services
quote these per project.

### 7.5 Can a substandard lot still be built on?

**Unresolved from primary sources.** ❓ Dallas Development Code §51A-4.404
("Minimum Lot Area for Residential Use") and the nonconforming-use provisions at
§51A-4.704 are the controlling sections, and
`codelibrary.amlegal.com` returns HTTP 403 / a Cloudflare challenge to every
automated request — the same limitation recorded at `PROPERTY-TYPES.md` §16(7).
Search-engine excerpts of §51A-4.404 confirm only the general prohibition
("a person shall not erect, alter, or convert any residential structure … to have
a smaller lot area than is allowed in the district regulations"), a
street-widening exception, and PD deference — **not** whether a pre-existing
substandard lot of record is grandfathered.

**Do not assume it is.** The practical answer is a **Board of Adjustment
variance** or a **replat**, both discretionary and both with cost and delay. Ask
Dallas Planning & Development (**214-670-4209**) about the specific parcel before
you bid. Given that 25.6% of the relevant inventory is substandard, this is the
highest-value unresolved question in this document.

---

## 8. Market direction as of mid-2026

**Direction: soft and bottoming, not falling.** Land specifically is
oversupplied.

| Indicator | Value | Date | Source |
|---|---|---|---|
| DFW vacant developed lots | **~110,000**, plus ~68,000 in the pipeline | year-end 2025 | 📊 Residential Strategies via [The Real Deal, 15 Jan 2026](https://therealdeal.com/texas/dallas/2026/01/15/dallas-fort-worth-housing-starts-slid-in-2025/) |
| DFW months of lot supply | **~32.5 months** (far above balanced) | year-end 2025 | 📊 same |
| DFW housing starts | ~60,000 peak (2022) → **~41,000 (2025)**; forecast 40,000–45,000 in 2026 | 2026 | 📊 same |
| DFW Q1 2026 starts | 11,106, **−4.3% YoY**; rolling 12-month **−10.5%** | Q1 2026 | 📊 same |
| Texas single-family permits | 2025 slowdown; **+1% to 155,000 units** forecast 2026 | 15 Jan 2026 | 📊 [TRERC 2026 Texas Real Estate Forecast](https://trerc.tamu.edu/reports/2026-texas-real-estate-forecast/) |
| Texas home sales | +2.5% to ~349,000 forecast 2026 | 15 Jan 2026 | 📊 same |
| Texas median price | ~$334,000 forecast year-end 2026, +1.3% | 15 Jan 2026 | 📊 same |
| **30-yr mortgage rate** | **5.0%–5.6% forecast for 2026** | 15 Jan 2026 | 📊 same |
| Texas market tone | "beginning to show signs of stabilization"; DFW showed "moderate YoY declines in both active listings and months of supply" | May 2026 data | 📊 [TRERC Texas Housing Insight, 23 Jul 2026](https://trerc.tamu.edu/reports/texas-housing-insight-july-2026/) |
| TX rural land, statewide | $5,246/acre, **+6.02% YoY** | Q1 2026, pub. 26 May 2026 | 📊 [TRERC Texas Rural Land Markets Q1 2026](https://trerc.tamu.edu/reports/texas-rural-land-markets-first-quarter-2026/) |
| TX Region 4 (Northeast Texas) | $8,960/acre, **+0.98% YoY**; 844 annualized sales, +1.32% | Q1 2026 | 📊 same |

**What this means for you specifically.** A 32.5-month regional lot supply is a
statement about *suburban master-planned* lots, not southern-sector infill —
different product, different buyer. But it sets the tone for every builder's
appetite: nobody is short of dirt in DFW in 2026. Falling mortgage rates
(5.0–5.6%) are the bullish counterweight, because infill builders' absorption is
rate-driven. **Net: this is a market where a buildable lot bought at 25–35% of
DCAD value still works, and a marginal lot bought at 60%+ does not.**

---

## 9. Carrying cost while it sits

### 9.1 Property tax — verified

2025 tax rates per $100 of valuation, from the Dallas County Tax Office 📄
[Dallas County — 2025 Tax Rates](https://www.dallascounty.org/departments/tax/tax-rates.php):

| Entity | M&O | I&S | **Total** |
|---|---:|---:|---:|
| Dallas County | 0.208765 | 0.006735 | **0.215500** |
| City of Dallas | 0.507500 | 0.191300 | **0.698800** |
| Dallas ISD | 0.751800 | 0.242035 | **0.993835** |
| Parkland Hospital | 0.203012 | 0.008988 | **0.212000** |
| Dallas College | 0.087607 | 0.018968 | **0.106575** |
| **Combined (City of Dallas + DISD)** | | | **2.226710 → 2.2267%** |

Annual tax on a vacant lot, at that rate:

| DCAD lot value | Annual tax |
|---:|---:|
| $20,000 | $445 |
| $45,000 | $1,002 |
| $56,000 | $1,247 |
| $70,000 | $1,559 |
| $110,000 | $2,449 |

⚠️ Rates differ in Lancaster, DeSoto, Grand Prairie, Seagoville, Duncanville,
Mesquite and the other cities on the list, and by ISD. Pull the specific
jurisdiction combination from the same page before you underwrite.
⚠️ **A vacant lot gets no homestead exemption and no cap** — you pay on full
market value, and DCAD reappraises annually.
⚠️ Post-judgment taxes are **not** in your minimum bid and survive the sale
(TC §33.52(d), `PROPERTY-TYPES.md` §1.3). Get the exact payoff at
[dallasact.com](https://www.dallasact.com/act_webdev/dallas/searchbyproperty.jsp).

### 9.2 Code enforcement and mowing

- **State authority is verified.** H&SC §342.007 gives the city a lien on filing
  a statement of expenses with the county clerk, with **10% interest** from the
  date the city paid, "inferior only to: (1) tax liens; and (2) liens for street
  improvements." ✅ (See `PROPERTY-TYPES.md` §1.3.)
- **The City of Dallas charge schedule (City Code §18-18) could not be
  retrieved** — `codelibrary.amlegal.com` blocks automated access. ❓ Same gap as
  `PROPERTY-TYPES.md` §16(7).
- **Vacant Property Registration is verified and cheap insurance**: $0 voluntary
  / $124 basic / $196 "problem property," $219 per monitoring inspection,
  registration expires after one year, "the new owner must register the property,"
  and failure to register carries "a fine of not less than $500 … not to exceed
  $2,000." 📄
  [City of Dallas VPR FAQ (PDF)](https://dallascityhall.com/departments/codecompliance/PublishingImages/Pages/Vacant-Property-Registration/Vacant%20Property%20Registration%20-%20Education%20FAQs.pdf)
  **Register voluntarily on day one. It is free.**
- **Practical mowing cadence** in Dallas is 2–6 cuts per growing season on an
  unfenced lot; costs unverified ❓ (`PROPERTY-TYPES.md` §3 carries a $300–$900/yr
  planning figure, also unverified). Get two quotes from a lot-clearing service
  and put the number in the model rather than the estimate.

### 9.3 Insurance

Vacant-land liability coverage ~$200–$400/yr is the repo's working figure and is
**not sourced**. ❓ Get quotes. What is verified: property insurance **is** a
recoverable "cost" if the owner redeems — TC §34.21(g)(2)(A)(i). ✅

### 9.4 Total annual carry, worked example

A 9,000 sf R-7.5 lot in 75241 (DCAD land value ≈ $63,000):

| Item | Annual |
|---|---:|
| Property tax @ 2.2267% | **$1,403** 📄 |
| Mowing, 4 cuts | ~$400 💬❓ |
| Liability insurance | ~$300 💬❓ |
| Vacant property registration | $0 voluntary 📄 |
| **Total** | **≈ $2,100/yr** |

Over a 16–20 month hold that is **$2,800–$3,500**, on top of post-judgment taxes,
recording, the §34.015 statement, and any quiet-title budget. On a $15,000 bid
that is a real 20%+ drag. **Carry is not the deal-killer; it is the reason a
marginal lot must be bought very cheap.**

---

## 10. MLS export spec — the authoritative layer

Run this yourself in Matrix. **Do not automate it, and do not let this tool touch
Matrix** (`docs/INTEGRATIONS.md`). A licensee's own manual report export is
ordinary permitted use; scraping is not.

### 10.1 The search

| Parameter | Setting |
|---|---|
| **Property type** | **Land** (NTREIS's land class). Also run a second pass on **Residential** filtered to lot-only/teardown if your board's conventions put small infill lots there. |
| **Property sub-type** | Include **Unimproved Land** and any "Residential Lot"/"Lots & Acreage" sub-type available. Note NTREIS moved commercial land to *Unimproved Land in Commercial Sale* — exclude that pass or tag it separately. |
| **County** | Dallas |
| **Status** | **Closed / Sold** (primary run). Then a second run at **Active + Pending** — the Active/Sold spread by ZIP is your asking-vs-clearing gap. Then a third at **Expired + Withdrawn** — for land this is the most informative status of all, because it tells you what *didn't* sell. |
| **Close date** | **Rolling 24 months** (e.g. 2024-08-01 → 2026-08-17). 12 months alone will be too thin per ZIP on land. |
| **Lot size** | Split the export at **1 acre**. Below 1 acre ≈ infill residential lot; above ≈ acreage/assemblage. Mixing them destroys the $/sf median. |
| **ZIPs** | 75203, 75208, 75210, 75211, 75212, 75215, 75216, 75217, 75223, 75224, 75227, 75232, 75233, 75236, 75237, 75241, 75253 + Lancaster 75134/75146, Seagoville 75159, Wilmer 75172, Hutchins 75141, Balch Springs 75180, DeSoto 75115, Duncanville 75116/75137, Grand Prairie 75050/75051, Mesquite 75149 |

### 10.2 Columns to export — minimum set

Identity and location:
`MLS Number` · `Full Street Address` · `City` · `State` · `Zip` · `County` ·
`Subdivision` · `Legal Description` (lot/block/addition) · `Parcel / Tax ID`
(this is the DCAD account number — **it is the join key to everything else in
this repo**) · `Latitude` / `Longitude` if available

Size and geometry:
`Lot Size Area` · `Lot Size Units` · `Lot Size Acres` · `Lot Size Square Feet` ·
`Lot Dimensions` · `Lot Features` (corner / cul-de-sac / interior / irregular)

Price and timing — **the whole point of the export**:
`Original List Price` · `List Price` · **`Close Price`** · `List Date` ·
`Contract/Pending Date` · **`Close Date`** · **`DOM`** · **`CDOM`** ·
`Price per Acre` if the field exists · `Concessions` / `Seller Contribution`

The five that separate a real analysis from a guess:
- **`Financing` / `Terms of Sale`** — Cash vs Conventional vs Owner-Financed.
  This is how you measure your own cash/title discount (§4.3).
- **`Zoning`** — free-text in NTREIS; still worth having.
- **`Utilities`**, `Water`, `Sewer`, `Electric`, `Gas` — "City Water / City
  Sewer" at the lot line vs "Septic / Well / None" is the difference between a
  buildable lot and a project (§7.4).
- **`Road Frontage Type` / `Road Surface Type`** — paved vs unimproved.
- **`Restrictions`** / `Easements` / `Development Status` / `Will Subdivide` —
  flags plats, deed restrictions and floodplain.

Also useful: `Special Listing Conditions` (REO / short sale / auction),
`Flood Plain` or `Zoning Description`, `Buyer Agent Firm` (repeat buyers = your
buyer list), and `Public Remarks` (where "builder ready," "utilities to site,"
"no restrictions" and "buyer to verify" actually live).

### 10.3 What to compute from it

1. **Median closed $/sf by ZIP**, sub-1-acre only. Compare to the DCAD table in
   §4.1 — the ratio *closed $/sf ÷ DCAD $/sf* is your calibration factor, and it
   tells you whether DCAD runs hot or cold in each ZIP.
2. **Median CDOM by ZIP and by lot-size band.** This is the real answer to §5.
3. **Sold ÷ (Sold + Expired + Withdrawn) by ZIP** — the absorption rate. A ZIP
   where half the land listings expire has no exit at any price.
4. **Cash vs financed $/sf spread** — your title-cloud discount (§4.3).
5. **Close ÷ Original List Price by ZIP** — how far land sellers actually come
   down.
6. **Repeat buyer agents / buyer firms** — cross-reference against the 34 named
   builders in §6.2.

### 10.4 Where the file lives

Save the export to **`data/comps/`** and add that directory to `.gitignore`.
**MLS data may not be redistributed**, so it must never enter a commit, a
published report, or an artifact. Once it is in place, the pipeline can compute
real price-per-square-foot and days-on-market by ZIP and retire the
`est_quick_sale_value` heuristic (currently a flat 65%-of-assessed discount) in
`auctionreview/analysis.py`. Keyed on `Parcel / Tax ID` → `account_nbr`, it joins
directly to the LGBS feed and the DCAD bulk file already in `data/dcad/`.

---

## 11. What this means for the current tax-sale list

### 11.1 A note on the data

The pipeline re-ran on **2026-08-17** and `data/properties.csv` now carries **25
properties, 15 of them vacant lots** — a much smaller feed than the 532-row
snapshot pulled on 2026-08-16 (390 vacant lots) that the submarket analysis in
§3.3 is based on. Both are the same universe; the smaller file is the live sale
set. Everything below is checked against the current file and against **DCAD 2026
certified** land records, joined on `account_nbr`. 📄

### 11.2 Every vacant parcel on the current list, against DCAD

| Status | Address | ZIP | Min bid | DCAD sf | Frontage | DCAD 2026 land value | $/sf | Zoning | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---|---|
| **SALE 9/1** | 6423 EVERGLADE RD | 75227 | $15,069 | 8,186 | 60′ | **$70,000** | 8.55 | R-7.5 | **Meets minimum. Best on the list.** Bid = 22% of DCAD |
| **SALE 9/1** | 6431 EVERGLADE RD | 75227 | $16,913 | 10,073 | 60′ | **$70,000** | 6.95 | R-7.5 | **Meets minimum.** Bid = 24% of DCAD. Same cause number, adjacent to 6423 |
| STRUCK OFF | 5935 CHELSEA AVE | 75241 | $14,356 | 9,007 | 63′ | $56,000 | 6.22 | R-7.5 | **Meets minimum.** Bid = 26% of DCAD. §34.05(i) negotiable |
| FUTURE | 2747 MARJORIE AVE | 75216 | $16,040 | 8,323 | 60′ | $90,000 land / **$379,730 total** | 10.81 | R-7.5 | ⚠️ **DCAD shows a $290k improvement.** The "vacant lot" class is stale — verify before treating as land |
| STRUCK OFF | 1426 CHESTER ST | 75050 (GP) | $9,030 | **562** | — | $4,250 | 7.56 | SF Dwelling-4 | ❌ **Sliver.** Bid is 2.1× DCAD value. The §34.0101 profile — only buyer is the neighbour |
| FUTURE | 272 W LAWSON RD | 75253 | $9,041 | *3* ⚠️ | — | $155,700 | — | — | ⚠️ DCAD area field looks corrupt. Verify on the DCAD map before any bid |
| FUTURE | 1902 S WOODY RD | 75253 | $4,521 | *1* ⚠️ | — | $30,000 | — | Agriculture | ⚠️ Same anomaly. Also ag-zoned — check ch. 23 rollback (`PROPERTY-TYPES.md` §4) |
| FUTURE | 513 ARMSTRONG RD | 75159 | $0 | 22,500 | 150′ | $120,000 | 5.33 | SF Dwelling R-1 | Seagoville. Large, good frontage; exurban, 15.5% ZIP vacancy |
| FUTURE | 3111 SHERWOOD AVE | 75134 | $0 | 16,000 | — | $88,000 | 5.50 | Commercial Transition | Not residential infill |
| FUTURE | 3475 ROY ORR BLVD | 75050 | $146,283 | 60,636 | — | $181,908 | 3.00 | Light Industrial | ❌ Over budget; industrial → Phase I |
| FUTURE | 605 E ROCK ISLAND RD | 75050 | $144,482 | 39,900 | — | $159,600 | 4.00 | Commercial | ❌ Over budget; negative equity flagged |
| FUTURE | 13 RICHARDSON ST | 75051 | $21,370 | 7,124 | — | $35,620 | 5.00 | **Heavy Industrial** | ❌ Bid = 60% of DCAD; industrial |
| FUTURE | 14 RICHARDSON ST | 75051 | $21,370 | 7,124 | — | $35,620 | 5.00 | **Heavy Industrial** | ❌ Same |
| FUTURE | 4445 W LEDBETTER DR | 75236 | $0 | 12,676 | — | $50,704 | 4.00 | Industrial Research | ❌ Industrial |
| FUTURE | 1420 N MACARTHUR BLVD | 75061 | $0 | 22,952 | — | $28,231 | 1.23 | Site Plan (detailed) | Irving; partial tract flagged |

### 11.3 Favour

**1. ZIP 75227 (Buckner Terrace / Pleasant Grove) — the standout.** 2.6%
vacancy — the tightest ZIP on the entire tax-sale list 📄. Only 308 vacant SF
lots against 11,709 houses. DCAD median $6.75/sf, median lot $65,000. **Both
Everglade Rd lots meet R-7.5 minimum area, have 60 ft frontage, and carry minimum bids at
22% and 24% of DCAD land value.** They are adjacent and share a cause number, so
diligence on one covers both, and a builder buying a pair on a built-out block is
a materially better story than a single orphan lot. **These are the two properties
on this list worth full diligence.**

**2. 75241 struck-off (5935 Chelsea Ave).** R-7.5, meets minimum, 63 ft frontage,
26% of DCAD value, and — critically — it is **struck-off**, so under TC §34.05(a)
the redemption clock ran from the *county's* deed, likely years ago, and
§34.05(i) makes the price negotiable below judgment (`PROPERTY-TYPES.md` §12).
10.1% ZIP vacancy is moderate, not great. **The lowest-risk learning purchase on
the list.**

**3. Structurally, when new inventory appears:** favour **75227, 75224, 75211,
75232, 75233, 75236** — built-out ZIPs with 1.6–5.9% vacancy where a vacant lot
is genuinely scarce. **75216 and 75217** are acceptable despite big absolute lot
counts, because their vacancy *ratios* (7.5% and 5.7%) are low and their housing
stock is enormous — a builder there has real end-buyer demand.

### 11.4 Avoid

**1. 75203, 75210, 75215 — the saturation trap.** 33.8%, 23.9% and 22.1% vacancy
📄. These carry the highest DCAD $/sf of the southern-sector ZIPs
($14.08 / $10.00 / $10.00), which makes them *look* like the good submarkets. They
are not. A builder in 75203 chooses among 1,290 vacant lots. **High appraised
value plus enormous substitute supply is the worst combination for a seller.**
These ZIPs also carried the second, fourth and fifth largest blocks of tax-sale
inventory in the 16 Aug snapshot — heavy supply meeting heavy supply.

**2. Anything zoned industrial, commercial or "commercial transition."** Six
parcels on the current list. Not residential infill, Phase I exposure, financed
buyers only (`PROPERTY-TYPES.md` §6). At a $50k cap: skip.

**3. 1426 Chester St.** 562 sf. Minimum bid is **2.1× DCAD value**. This is the
lot that exists to teach you what a remnant looks like.

**4. Lancaster 75134/75146 and DeSoto 75115.** DCAD medians of $3.82–$4.00/sf on
13,600–17,500 sf lots. Cheap per foot, but in the 16 Aug snapshot the *median
minimum bid equalled the full DCAD value* in both Lancaster ZIPs — no margin at
the floor. Only worth it at a deep struck-off discount.

**5. 75237.** DCAD median $0.98/sf. That is the market telling you those parcels
are not building sites.

### 11.5 The five diligence steps that follow from this document

For each of the two Everglade lots and Chelsea Ave, before 1 September:

1. **Confirm it is a legal building site.** Survey Records Vault, Room 314, Oak
   Cliff Municipal Center — is it platted, or was a building permit issued before
   1 Aug 1984? 📄 If neither, add ~$3,750 in City plat fees plus surveyor. (§7.3)
2. **Drive it.** Paved street? Water and sewer in the street? Curb? Alley? Corner
   or interior? Houses on both sides? (§7.4, §2.1)
3. **Call three builders from the §6.2 list** and ask what they pay per foot on
   that block, and what frontage/size they require.
4. **Knock on both neighbours' doors.** They are your likeliest buyer, and the
   City's own program tells you their alternative is DCAD value with a 3-year
   covenant (§6.1).
5. **Check DCAD for a homestead exemption on the account** — a contiguous lot
   inside a §11.13 homestead account flips you from 180 days to two years
   (`PROPERTY-TYPES.md` §1.2). Then pull the exact post-judgment tax payoff at
   dallasact.com.

---

## 12. What I could NOT source

Listed explicitly. Do not treat any of these as established.

1. **Sold prices for Dallas County vacant land — from any public source.**
   Structural, not a research failure: Texas is a non-disclosure state. Every
   price figure in §4.1 is a DCAD *appraised* value. **Your MLS export (§10) is
   the only way to close this gap.**
2. **Days on market for vacant land in Dallas County.** TRERC's Dallas County
   tool and MetroTex's monthly reports are residential-only. The "land runs 2–3×
   longer than houses" figure is an industry rule of thumb from a land-brokerage
   blog, not a Texas statistic, and the 128–192 day planning number derived from
   it is arithmetic on a rule of thumb.
3. **The tax-deed / cloudy-title price discount.** No sourced percentage exists in
   public commentary. Quiet-title *cost* commentary ($3,000–$5,000, 6+ months) is
   available but is industry material, not primary. Derive the discount from the
   cash-vs-financed spread in your own export.
4. **Whether a substandard lot of record can be built on in Dallas.** Dallas
   Development Code §51A-4.404 and §51A-4.704 are the controlling sections and
   `codelibrary.amlegal.com` blocks automated retrieval (HTTP 403 / Cloudflare).
   **This is the highest-value unresolved question here**, because 25.6% of the
   relevant inventory is substandard. Call Planning & Development, 214-670-4209.
5. **Dallas City Code §18-18** — the mowing/lot-cleaning charge schedule and
   administrative fee. Same amlegal blocking. State authority (H&SC §342.007,
   10% interest) is verified; the City's dollar figures are not.
6. **Water/wastewater main extension and paving escrow costs** in Dallas. The
   *requirement* is verified verbatim from the plat affidavit; the *cost* is
   quoted per project by Dallas Water Utilities and Development Services.
7. **Surveyor (RPLS) fees, vacant-land liability insurance premiums, and mowing
   service prices.** Market prices; get quotes. Carried in §9 as planning
   assumptions only.
8. **Dallas Area Habitat for Humanity's lot-acquisition criteria** — minimum size,
   target ZIPs, price paid. They are on the City's qualified-developer list and
   they buy lots; the criteria are not published. Call them.
9. **Current new-single-family permit counts by ZIP.** Dallas OpenData's Building
   Permits dataset (`e7gq-4sah`) only spans 01/2019–12/2019 despite a recent
   "updated" timestamp; no current permit dataset is published. The
   nearest available proxies are the DCAD vacancy ratios in §3.1 and the CHDO
   half-mile build test in §6.2.
10. **DCAD's per-parcel land rate reliability at the individual-lot level.** The
    methodology is verified 📄 and the medians in §4.1 are sound as ZIP-level
    benchmarks, but mass appraisal carries wide per-parcel error, and 2026
    certified values reflect a 1 Jan 2026 appraisal date. Note also that DCAD
    reappraises on a rolling basis — some accounts were last physically
    reappraised in 2022–2023.
11. **NTREIS/Matrix exact field labels.** The spec in §10.2 uses RESO-standard
    names; NTREIS's Matrix labels differ in places, and the public NTREIS listing
    guide PDF I attempted to retrieve 404s. Confirm the exact column names in
    Matrix's export builder — the *concepts* are right even where a label differs.
12. **Two DCAD area anomalies on the current list** (272 W Lawson Rd shows 3 sf;
    1902 S Woody Rd shows 1 sf, both against five- and six-figure land values).
    Almost certainly a unit-of-measure error in the source record. Verify on the
    DCAD map before acting on either.

---

### Primary sources used

**City of Dallas**
- [Chapter 51A Zoning District Standards (PDF)](https://dallascityhall.com/departments/sustainabledevelopment/planning/DCH%20Documents/ZoningDistrictStandards.pdf)
- [PLATTING — Guidelines for Submission & Processing, 12/2024 (PDF)](https://dallascityhall.com/departments/sustainabledevelopment/DCH%20documents/PLAT%20GUIDELINES%2012-2024.pdf) — incl. §303.13.3.4 fee schedule
- [Texas Senate Bill 15 Information Sheet, 8 Sep 2025 (PDF)](https://dallascityhall.com/departments/pnv/Documents/AH%20Memos/SB%2015%20Public%20Info%20Sheet.pdf)
- [Urban Land Bank Demonstration Program Plan FY 2025-26 (PDF)](https://dallascityhall.com/departments/building-services/real-estate/DCH%20Documents/Land%20Bank/Urban%20Land%20Bank%20Demonstration%20Program%20Plan%20Fiscal%20Year%202025-2026%20(01022026%20kl)(REV%202.3.2026).pdf) — Attachments A, C, D
- [Dallas Housing Acquisition and Development Corporation (dallaslandbank.com)](https://dallaslandbank.com/) — 214-671-5337
- [Vacant Property Registration FAQ (PDF)](https://dallascityhall.com/departments/codecompliance/PublishingImages/Pages/Vacant-Property-Registration/Vacant%20Property%20Registration%20-%20Education%20FAQs.pdf)
- [Dallas Housing Finance Corporation](https://www.dallasecodev.org/257/Dallas-Housing-Finance-Corporation) · [Dallas Public Facility Corporation](https://dallascityhall.com/government/Boards-and-Commissions/Dallas-Public-Facility-Corporation/Pages/default.aspx)

**Dallas County / DCAD**
- [Dallas County — 2025 Tax Rates](https://www.dallascounty.org/departments/tax/tax-rates.php)
- [DCAD Residential Property Valuation Process, rev. 04/2025 (PDF)](https://www.dallascad.org/ViewPDFs.aspx?type=1&id=%5C%5CDCAD.ORG%5CWEB%5CWEBDATA%5CWEBFORMS%5CFAQ%5CRES_PROP_VAL_PROCESS.PDF)
- **DCAD bulk data, `data/dcad/DCAD2026_CERTIFIED_07232026.zip`** — `LAND.CSV`,
  `ACCOUNT_INFO.CSV`, `ACCOUNT_APPRL_YEAR.CSV`; certified 23 Jul 2026, appraisal
  date 1 Jan 2026; all §3.1, §4.1, §7.1 and §11.2 figures computed from it on
  2026-08-17

**Texas Real Estate Research Center (Texas A&M)**
- [2026 Texas Real Estate Forecast, 15 Jan 2026](https://trerc.tamu.edu/reports/2026-texas-real-estate-forecast/)
- [Texas Housing Insight, July 2026 (May 2026 data)](https://trerc.tamu.edu/reports/texas-housing-insight-july-2026/)
- [Texas Rural Land Markets, Q1 2026, pub. 26 May 2026](https://trerc.tamu.edu/reports/texas-rural-land-markets-first-quarter-2026/)
- [The Shifting Dynamics of Small and Large Land Tracts, 19 Mar 2026](https://trerc.tamu.edu/blog/the-shifting-dynamics-of-small-and-large-land-tracts/)
- [Dallas County Housing Activity](https://trerc.tamu.edu/housing-activity-data/county/dallas-county/)

**Statutes**
- [TC §34.0101](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.0101) ·
  [TC §34.05](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.05) ·
  [TC §34.21](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.21) ·
  [TC §33.54](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.33.htm#33.54)
- [LGC ch. 379C (Urban Land Bank Demonstration Act)](https://statutes.capitol.texas.gov/Docs/LG/htm/LG.379C.htm) —
  cited via the City's Plan; the statute page itself returned only a navigation
  index to automated retrieval
- [H&SC §342.007](https://statutes.capitol.texas.gov/Docs/HS/htm/HS.342.htm#342.007)

**Market press and aggregates (📊 / 💬 / 🏷️)**
- [The Real Deal — DFW housing starts slid in 2025, 15 Jan 2026](https://therealdeal.com/texas/dallas/2026/01/15/dallas-fort-worth-housing-starts-slid-in-2025/) (data attributed to Residential Strategies)
- [NBC 5 / Dallas Morning News — Vacant lots plague southern Dallas, 21 Jul 2026](https://www.nbcdfw.com/news/local/dallas-morning-news/vacant-lots-plague-southern-dallas-as-builders-balk-at-infrastructure-costs/4052208/)
- [MetroTex Housing Market Reports](https://www.mymetrotex.com/market-reports/) · [DFW Agent Magazine MetroTex reports](https://dfwagentmagazine.com/2026/02/16/metrotex-housing-report-jan-2026/)
- [LienSuite — Quiet Title Action in Texas: Cost & Timeline](https://liensuite.com/blog/quiet-title-action-texas-cost-timeline) · [Tax Title Services — Quiet Title Texas](https://www.taxtitleservices.com/quiet-title-action-texas)
- [Landmodo — How long does it take to sell land](https://www.landmodo.com/blog/933/how-long-does-it-take-to-sell-land-what-sellers-need-to-know-in-2026)
- [Redfin — Oak Cliff land](https://www.redfin.com/neighborhood/49795/TX/Dallas/Oak-Cliff/land) · [Redfin — Fair Park land](https://www.redfin.com/neighborhood/765024/TX/Dallas/Fair-Park/land) (🏷️ asking prices)
- [Dallas Area Habitat for Humanity](https://dallasareahabitat.org/homes-and-neighborhoods/)

*Compiled 2026-08-17.*
