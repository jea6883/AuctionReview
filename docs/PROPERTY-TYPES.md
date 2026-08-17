# Property types at a Dallas County tax sale — what to target and why

Screening research for a cash bidder, **not legal advice**. Nothing here is a
substitute for reading the judgment and having a Texas real-estate attorney look
at a specific property before you bid.

**How to read the citations.** Every rule below is tagged:

- ✅ **verified against statute text** — I pulled the section from
  `statutes.capitol.texas.gov` and the quoted language is verbatim.
- 📄 **verified against an official county/city document** — Dallas County Tax
  Office, Dallas County Public Works, City of Dallas, or the LGBS sale feed.
- 💬 **attorney / industry commentary only** — plausible, widely repeated, but I
  could not confirm it from a primary source. Treat as a planning assumption.
- ❓ **could not verify** — listed explicitly in the last section.

Statutory abbreviations: **TC** = Tex. Tax Code, **PC** = Tex. Property Code,
**OC** = Tex. Occupations Code, **LGC** = Tex. Local Government Code,
**H&SC** = Tex. Health & Safety Code.

---

## 0. What is actually for sale in Dallas County

Before the theory: this is the live inventory from the LGBS feed the tool already
consumes, pulled 2026-08-16 for the **2026-09-01** sale.

| Bucket | Count | Class mix | Median min bid | Median adjudged value | Count with min bid ≤ $50k |
|---|---|---|---|---|---|
| `SALE` (scheduled online auction) | 31 (23 active, 8 cancelled) | A1 ×20, C1 ×10, B1 ×1 | $31,032 | — | 20 of 30 |
| — A1 single-family | 20 | | $40,715 | $180,930 | 11 |
| — C1 vacant lot | 10 | | $18,187 | $51,495 | 8 |
| — B1 multifamily | 1 | | $14,499 | $282,630 | 1 |
| `STRUCK OFF` (county resale inventory) | 78 | C1 ×64, A1 ×14 | $43,505 | — | 49 |
| — C1 vacant lot | 64 | | $38,937 | $35,000 | 45 |
| — A1 single-family | 14 | | $84,162 | $123,645 | 4 |
| `FUTURE SALE` (judgment, no sale date) | 423 | mixed incl. F1, C1, A1 | — | — | — |

Source: `https://taxsales.lgbs.com/api/property_sales/?county=DALLAS%20COUNTY&state=TX`,
detail records fetched per `uid`. 📄

**Three things fall out of this table immediately:**

1. **Whole categories on your list do not appear in Dallas's current inventory.**
   No condos, no mineral interests, no ag tracts, no mobile homes, no F1/F2
   commercial in the September `SALE` set. They show up in the `FUTURE SALE`
   pool (F1 commercial does) and occasionally at auction, but you should not
   build a strategy around them. The realistic menu is **A1, C1, and the
   struck-off C1 pile**.
2. **Struck-off vacant lots are usually underwater.** Median min bid $38,937
   against median adjudged value $35,000. They did not sell because the
   judgment exceeded the land's worth. That is exactly the situation TC
   §34.05(i) exists to fix — see §12 below.
3. **The auction is small.** ~23 live properties a month. Your competition is
   concentrated. Twenty of thirty have a minimum bid inside your $50k cap, so
   your cap is not the binding constraint — your diligence bandwidth is.

---

## 1. The six rules that drive every decision

Read these once; the per-type sections below are mostly deltas from here.

### 1.1 Redemption period and premium — TC §34.21

> **§34.21(a)** "The owner of real property sold at a tax sale to a purchaser
> other than a taxing unit **that was used as the residence homestead of the
> owner or that was land designated for agricultural use when the suit or the
> application for the warrant was filed**, or the owner of a **mineral
> interest** sold at a tax sale to a purchaser other than a taxing unit, may
> redeem the property **on or before the second anniversary of the date on which
> the purchaser's deed is filed for record** by paying the purchaser the amount
> the purchaser bid for the property, the amount of the deed recording fee, and
> the amount paid by the purchaser as taxes, penalties, interest, and costs on
> the property, plus a redemption premium of **25 percent** of the aggregate
> total if the property is redeemed during the first year of the redemption
> period or **50 percent** of the aggregate total if the property is redeemed
> during the second year."

> **§34.21(e)** "The owner of real property sold at a tax sale **other than**
> property that was used as the residence homestead … or that was land
> designated for agricultural use … or that is a mineral interest, may redeem
> the property in the same manner … except that: (1) the owner's right of
> redemption may be exercised **not later than the 180th day following the date
> on which the purchaser's or taxing unit's deed is filed for record**; and
> (2) the redemption premium payable … **may not exceed 25 percent**."

✅ [TC §34.21](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.21)

Three points a first-timer gets wrong:

- **The controlling date is when the tax SUIT was filed, not sale day, not
  today.** "…when the suit or the application for the warrant was filed." So a
  house that was homestead when the city sued in 2021 and has been a vacant
  shell ever since still carries the **2-year** window. ✅
- **The clock starts when YOUR deed is FILED for record**, not on sale day. Sit
  on the deed for six weeks and you have added six weeks to your own wait. ✅
- **"Land designated for agricultural use" has a narrow statutory meaning** for
  redemption purposes: **§34.21(g)(1)** "means land for which an application for
  appraisal under Subchapter C or D, Chapter 23, **has been finally approved**."
  An unapproved or lapsed application does not extend the period. ✅

### 1.2 "Residence homestead" for redemption means the §11.13 tax-exemption homestead — which requires a STRUCTURE

**§34.21(g)(4)**: "'Residence homestead' has the meaning assigned by Section
11.13." ✅

**§11.13(j)(1)**: "'Residence homestead' means **a structure** (including a
mobile home) or a separately secured and occupied portion of a structure
(**together with the land, not to exceed 20 acres**, and improvements used in
the residential occupancy of the structure, **if the structure and the land and
improvements have identical ownership**) that: (A) is owned by one or more
individuals…; (B) is **designed or adapted for human residence**; (C) is **used
as a residence**; and (D) is **occupied as the individual's principal
residence** by an owner…"
✅ [TC §11.13](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.11.htm#11.13)

**This is the single most useful thing in this document for your vacant-lot
strategy.** The constitutional homestead (Tex. Const. art. XVI §51: "the
homestead in a city, town or village, shall consist of **lot or contiguous lots
amounting to not more than 10 acres of land**, together with any improvements on
the land" ✅
[art. XVI §51](https://statutes.capitol.texas.gov/Docs/CN/htm/CN.16.htm#51);
PC §41.002(a): "not more than 10 acres of land **which may be in one or more
contiguous lots**" ✅
[PC §41.002](https://statutes.capitol.texas.gov/Docs/PR/htm/PR.41.htm#41.002))
is a **creditor-protection** doctrine. It is a different test from §11.13, and
**§34.21 does not use it**.

Consequences:

- A bare contiguous lot with its own CAD account and no structure is **not** a
  §11.13 residence homestead on its own terms → **180 days**, not 2 years.
- **But** the §11.13 definition sweeps in "the land, not to exceed 20 acres…used
  in the residential occupancy of the structure, if the structure and the land
  …have identical ownership." If the CAD carries the vacant lot *inside* the
  homestead account, or the neighbor's yard demonstrably serves the house and is
  in identical ownership, the 2-year period is live. **Pull the DCAD record for
  the specific account and check whether an HS exemption is coded on it.** 📄
  [dallascad.org](https://dallascad.org)
- **The constitutional homestead does not stop the sale.** TC §32.05(a): "A tax
  lien on real property **takes priority over a homestead interest** in the
  property." ✅
  [TC §32.05](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.32.htm#32.05)
- ⚠️ **Ambiguity, flagged honestly:** §34.21 cross-references §11.13, but
  **§33.54(a)(2)(A) (the limitations period) says only "the residence homestead
  of the owner" with no cross-reference**, and §33.54(a)(2)(B) uses a *broader*
  ag test — "land **appraised or eligible to be appraised** under Subchapter C
  or D, Chapter 23." ✅ So it is entirely possible to have a **180-day
  redemption period but a 2-year limitations period** on the same parcel. Assume
  the longer of the two when you plan an exit. I could not find a statutory
  reconciliation of the two definitions. ❓

### 1.3 What survives the sale

The deed conveys only what the defendant owned, and only the liens of parties
**named and served** are wiped.

> **§34.01(n)** "The deed vests good and perfect title in the purchaser or the
> purchaser's assigns **to the interest owned by the defendant in the property
> subject to the foreclosure**, including the defendant's right to the use and
> possession of the property, **subject only to** the defendant's right of
> redemption, **the terms of a recorded restrictive covenant running with the
> land that was recorded before January 1 of the year in which the tax lien on
> the property arose, a recorded lien that arose under that restrictive covenant
> that was not extinguished in the judgment** foreclosing the tax lien, **and
> each valid easement of record as of the date of the sale that was recorded
> before January 1 of the year the tax lien arose**. The deed may be impeached
> only for fraud."
> ✅ [TC §34.01](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.01)

> **§34.01(q)** "A sale of property under this section to a purchaser other than
> a taxing unit: (1) **extinguishes each lien securing payment of the delinquent
> taxes, penalties, and interest … included in the judgment**; and (2) does not
> affect the personal liability of any person for those taxes…" ✅

| Interest | Survives? | Authority |
|---|---|---|
| **Post-judgment taxes** (accrued after judgment date) | **Yes — always.** Not in your minimum bid. | §33.52(d): "a taxing unit's claim for taxes that become delinquent after the date of the judgment is **not affected** by the entry of the judgment or a tax sale conducted under that judgment." ✅ |
| **Current-year prorated tax** | Yes (TC §26.10 proration) | §34.05(k) references it explicitly ✅ |
| **Recorded easements** predating Jan 1 of the tax-lien year | **Yes** | §34.01(n) ✅ |
| **Recorded restrictive covenants** predating Jan 1 of the tax-lien year | **Yes** | §34.01(n), §32.05(c)(2) ✅ |
| **Federal tax liens** — IRS not joined | **Yes, survives in full** | 26 U.S.C. §7425(a); 28 U.S.C. §2410(a) ✅ |
| **Federal tax liens** — IRS joined and served | Extinguished, **but** the U.S. gets **120 days** to redeem from you | 28 U.S.C. §2410(c): "with respect to a lien arising under the internal revenue laws the period shall be **120 days** or the period allowable for redemption under State law, whichever is longer" ✅ |
| **HOA / condo assessments accrued BEFORE the sale** | **Usually extinguished** | §32.05(d): a tax sale "extinguishes the lien … for all amounts that accrued before the date of sale if (1) the holder … is joined … **by virtue of a notice of the lien on record** at the time the action is commenced; **or (2) the notice of lien is not of record** at the time the action is commenced, **regardless of whether the holder … is made a party**." ✅ Survival risk is the narrow middle case: notice of lien WAS recorded but the association was NOT joined. |
| **HOA / condo assessments accruing AFTER the sale** | **Yes — and they are yours** | PC §82.113(l): "Foreclosure of a tax lien attaching against a unit under Chapter 32, Tax Code, **does not discharge** the association's lien for assessments … for amounts becoming due to the association **after the date of foreclosure** of the tax lien." ✅ |
| **Municipal mowing/weed liens** not named in the judgment | **Yes** | H&SC §342.007(d): the lien "is inferior only to: (1) tax liens; and (2) liens for street improvements" ✅ — inferior in *priority*, but not extinguished unless the city was joined and its claim adjudicated |
| **Municipal demolition / substandard-building liens** | **Yes**, unless joined | LGC §214.001(o): "the lien is a **privileged lien subordinate only to tax liens**" ✅ |
| **Abstracts of judgment, child-support liens, mortgages** | **Survive if the holder was not named and served** | Follows from §34.01(n) — the deed conveys the defendant's interest "subject only to" the listed items; a non-party's lien is unaffected. See also §33.44/§33.445 (joinder duties) ✅ |
| **Unknown heirs / unserved cotenants** | **Yes** | §33.54(b): if a non-served person pays taxes during the limitations period, "**that limitations period does not apply to that person**" — unlimited exposure ✅ |

⚠️ Dallas County says the quiet part out loud in its own resale FAQ: "**There is
no guarantee that all ownership and lien interests have been accounted for and
extinguished by the judgment**, nor can we guarantee against any other possible
defects in the tax sale or underlying judgment." 📄
[Dallas County Tax Foreclosure Resale FAQ (PDF)](https://www.dallascounty.org/Assets/uploads/docs/public-works/TaxFCResaleFAQ_2024_Bids.pdf)

### 1.4 What you may DO during redemption — and what you get paid back

**You get possession and you keep the rents.**

> **§34.21(h)** "The right of redemption **does not grant or reserve in the
> former owner** of the real property the right to the use or possession of the
> property, **or to receive rents, income, or other benefits from the property**
> while the right of redemption exists." ✅

Combined with §34.01(n) ("including the defendant's right to the use and
possession"), this means: from the day the deed is recorded you may take
possession, secure, board, mow, insure, and **rent it out and keep every dollar**
— and rents are **not** credited against a redemption. (Contrast PC §82.113(g)
for HOA foreclosures, where rents *are* credited. The tax-sale rule is more
favorable to you.) ✅

**But your recoverable "costs" are a closed statutory list.** If the owner
redeems, you get: your bid + the deed recording fee + taxes/penalties/interest
you paid + "costs" + the 25%/50% premium. "Costs" is defined:

> **§34.21(g)(2)** "'Costs' includes:
> **(A)** the amount **reasonably spent by the purchaser for maintaining,
> preserving, and safekeeping the property**, including the cost of:
> **(i)** property insurance;
> **(ii)** repairs or improvements **required by a local ordinance or building
> code or by a lease of the property in effect on the date of the sale**;
> **(iii)** discharging a lien imposed by a municipality to secure expenses
> incurred by the municipality in remedying a health or safety hazard on the
> property;
> **(iv)** dues or assessments for maintenance paid to a property owners'
> association under a recorded restrictive covenant to which the property is
> subject; and
> **(v)** impact or standby fees imposed under the Local Government Code or
> Water Code and paid to a political subdivision; **and**
> **(B) if the purchaser is a taxing unit** to which the property is bid off
> under Section 34.01, personnel and overhead costs reasonably incurred by the
> purchaser in connection with maintaining, preserving, safekeeping, managing,
> and reselling the property." ✅

**What is NOT on that list — and therefore not recoverable from a redeeming owner:**

- **Voluntary repairs, rehab, or renovation.** Subparagraph (ii) recovers repairs
  only if **required by ordinance/code or by a pre-existing lease**. A new roof
  because you wanted a nicer flip is money you will not see again.
- **New construction.** Building a house on a redeemed lot is a total loss of the
  build cost. **Do not build during the redemption window.**
- **Your own labor, time, and overhead.** Subparagraph (B) grants personnel and
  overhead **only to a taxing unit**. By its terms it is not available to you.
- **Quiet-title suit costs, title work, survey, attorney's fees, closing costs.**
  Not listed.
- **Interest or opportunity cost on your capital.** Not listed — the 25%/50%
  premium *is* your return.
- **Routine mowing and utilities** are the grey zone: arguably "maintaining,
  preserving, and safekeeping" under (A), and clearly recoverable if the mowing
  discharges a municipal health/safety lien under (iii). Keep receipts and tie
  each expense to a code citation or a city notice.
- **Demolition** is recoverable only if you can put it inside (ii) or (iii) — a
  city demolition order or a municipal health/safety-hazard lien. Demolishing on
  your own initiative is at your risk.

**And there is a 10-day trap that can zero out even valid costs:**

> **§34.21(i)** "…The purchaser … shall itemize all amounts spent on the property
> in costs and deliver the itemization in writing to the owner **not later than
> the 10th day after the date the written request is received**. … **Only those
> amounts included in the itemization provided to the owner may be allowed as
> costs for purposes of redemption**." ✅

Practical rule: **keep a running itemized cost ledger from day one**, with
receipts, so you can answer a redemption request inside ten days. Miss it and
you are redeemed out at bid + taxes + premium with zero cost recovery.

### 1.5 §33.54 limitations — the real gate on your exit

> **§33.54(a)** "…an action relating to the title to property may not be
> maintained against the purchaser of the property at a tax sale unless the
> action is commenced: **(1) before the first anniversary of the date that the
> deed … is filed of record**; or **(2) before the second anniversary … if on
> the date that the suit to collect the delinquent tax was filed the property
> was: (A) the residence homestead of the owner; or (B) land appraised or
> eligible to be appraised under Subchapter C or D, Chapter 23.**"
>
> **§33.54(c)** "When actions are barred by this section, the purchaser at the
> tax sale or the purchaser's successor in interest **has full title to the
> property, precluding all other claims**." ✅
> [TC §33.54](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.33.htm#33.54)

> **§34.08(b)** "A person may not commence an action challenging the validity of
> a tax sale after the time set forth in Section 33.54(a)(1) or (2) … **against a
> subsequent purchaser for value who acquired the property in reliance on the tax
> sale**. The purchaser may **conclusively presume that the tax sale was valid**
> and shall have full title … subject only to recorded restrictive covenants and
> valid easements of record set forth in Section 34.01(n) and subject to
> applicable rights of redemption." ✅

**Practical effect on your exit:**

- **Title insurance.** Underwriters generally will not insure a tax-sale title
  until the redemption period AND the §33.54 limitations period have both run,
  and most want a quiet-title judgment on top. 💬 Dallas County itself only says
  "Underwriting practices vary from one company to the next … You may explore
  your options with a title company or fee attorney office of your choice **prior
  to making your purchase**." 📄 I could not verify a specific Texas title
  underwriting rule from a primary source ❓ — **call two underwriters before you
  bid and ask what they need.**
- **A financed buyer cannot close** without an owner's policy, because the lender
  requires a loan policy. So until you have insurable title your buyer pool is
  **cash only**, at a cash discount. That discount is the real cost of the
  no-warranty deed — bigger than the quiet-title fee.
- **Timeline math for a clean vacant lot:** 180-day redemption (from deed
  recording) + 1-year §33.54 bar (also from deed recording, so it runs
  concurrently) → **~12 months to a defensible title**, plus quiet-title suit
  time if the underwriter requires it. For a former homestead: **~24 months**.
- ⚠️ §33.54(b) is the crack in the wall: it does **not** bar a person who was
  never served and who paid taxes during the period. Unserved heirs are the
  classic example. This is why the judgment and the service list matter more than
  the property.
- 💬 Secondary sources sometimes state a "three-year statute of limitations to
  challenge a Texas tax sale." That does not match §33.54. The three- and
  five-year figures come from the general adverse-possession statutes
  (Civ. Prac. & Rem. Code ch. 16), not from the tax code. **Use §33.54.** ✅

### 1.6 Possession — TC §33.51

> **§33.51(a)** "If the court orders the foreclosure of a tax lien and the sale
> of real property, the judgment **shall provide for the issuance … of a writ of
> possession** to the purchaser at the sale or to the purchaser's assigns **no
> sooner than 20 days following the date on which the purchaser's deed … is filed
> of record**."
>
> **§33.51(b)** "The officer charged with executing the writ shall place the
> purchaser … in possession … **without further order from any court** … subject
> to any notice to vacate that may be required to be given to a tenant under
> Section 24.005(b), Property Code."
>
> **§33.51(c)(1)** requires the officer to post a warning on the front door "not
> sooner than the 10th day after the date the warning is posted." ✅
> [TC §33.51](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.33.htm#33.51)

So: **deed recorded → wait 20 days → writ issues → 10-day posted warning →
removal.** Roughly **30–45 days minimum** on an occupied house, and only if the
judgment actually provided for the writ. **Read the judgment before you bid** —
if it omitted the writ language you are looking at a separate eviction or
trespass-to-try-title suit. Note this is far cheaper and faster than a normal
Texas eviction, which is a genuine advantage of buying at a *tax* sale rather
than at a lender's foreclosure.

---

## 2. Comparison table

Redemption column assumes the property's status **when the tax suit was filed**.
"Redemption likelihood" is my judgment from the economics, **not data** — I found
no published Texas redemption-rate statistics. ❓

| Type | Redemption | Premium | Redemption likelihood | Limitations (§33.54) | Worst surviving risk | Realistic time to a clean sale |
|---|---|---|---|---|---|---|
| Vacant platted city lot | **180 days** | 25% | Low | 1 yr | Municipal mowing/weed liens; unbuildable geometry | ~12 mo |
| Vacant lot contiguous to owner's home | **2 yrs if inside the §11.13 homestead account** | 25/50% | Moderate | 2 yrs | Same + wrong-guess-on-redemption | ~24 mo |
| Larger / rural / ag tract | **2 yrs if 1-d or 1-d-1 finally approved** | 25/50% | Moderate | 2 yrs | **Rollback taxes**; landlocked; septic/water | 24 mo+ |
| Improved single-family (owner-occupied) | **2 yrs** | 25/50% | **High** | 2 yrs | Occupant; condition; post-judgment taxes | 24 mo+ |
| Improved single-family (rental/vacant) | **180 days** | 25% | Moderate | 1 yr | Occupant; demolition lien | ~12 mo |
| Commercial (F1/F2) | 180 days | 25% | Low–moderate | 1 yr | **Environmental (Phase I)**; ADA; tenant estoppels | 18 mo+ |
| Multifamily (B) | 180 days unless owner-occupied unit | 25% | Moderate | 1 yr | Tenants in possession; code cases | 18 mo+ |
| Condominium | 180 days unless homestead | 25% | Moderate | 1–2 yrs | **Post-sale assessments (PC §82.113(l))**; association can foreclose | 12–24 mo |
| Mobile / manufactured home | 180 days unless it *is* the homestead structure | 25% | Low | 1 yr | **May be personal property / may not convey / may be towed** | Unpredictable |
| Mineral interest | **2 yrs — always** | 25/50% | Low | 1 yr (not homestead/ag) | No surface rights; valuation opacity | 24 mo+ |
| Undivided fractional interest | Follows the underlying property | 25/50% | Low | 1–2 yrs | **Cotenants; UPHPA buyout; partition suit** | 24 mo+, litigated |
| Struck-off / county resale | **Runs from the date the TAXING UNIT's deed was recorded** — often already expired | n/a to you | Often already run | Runs from taxing unit's deed | Negotiable price; long-dead judgments | 3–6 mo if redemption already expired |
| "Future sale" | Not purchasable yet | — | — | — | Not an asset, a lead list | n/a |

---

## 3. Vacant platted city lot (class C1)

**The type you are already leaning toward. Your instinct is right, for the right
reason and one extra reason you may not have considered.**

**Pros**

- **180-day redemption, 25% premium max** — §34.21(e). ✅ Half the wait of a
  homestead and half the maximum premium exposure.
- **No occupant, no writ of possession, no tenant, no eviction.** §33.51 never
  comes into play.
- **Cheapest carry of any type.** No structure means no vacant-dwelling policy,
  no roof, no plumbing freeze, no fire risk, no boarding.
- **Cheapest entry.** Sept 2026 median C1 minimum bid: $18,187 against $51,495
  median adjudged value — an equity ratio near 2.8×, comfortably inside your
  $50k cap with room for two or three at a time. 📄
- **Genuinely liquid exit if it is buildable**: infill builders and adjacent
  neighbors buy lots for cash and do not need title insurance for a land
  assemblage or a side-yard purchase.

**Cons**

- **"Vacant lot" in a tax-sale list frequently means "unbuildable remnant."**
  Drainage strips, alley slivers, landlocked interior parcels, lots split by a
  creek, and lots under a floodway. The tool already flags no-situs-address and
  sub-$10k-value parcels for this reason (`CHECKLIST.md` §1, §2).
- **Zoning/plat may not permit a house.** Dallas County: "Land use is governed by
  regulations issued by the zoning district … it is suggested that you perform a
  thorough investigation and contact the city." 📄 A lot below the district's
  minimum area, or an unplatted remnant, needs a replat before a permit.
- **Municipal mowing and weed liens attach and keep attaching.** H&SC §342.007
  gives the city a lien on filing a statement of expenses with the county clerk,
  with **10% interest** from the date the city paid. ✅
- **Cities do not always get joined**, so old mowing liens can survive the
  judgment. Order a deed-records search on the owner name **and** the legal
  description.

**Rules you probably do not know**

- **Dallas Vacant Property Registration.** The City of Dallas requires vacant
  lots and buildings to be registered on ownership change, with a tiered fee:
  **$0 voluntary / $124 basic / $196 "problem property"**, plus **$219 per
  monitoring inspection** for problem properties; registrations **expire after
  one year**; "**Ownership change: The new owner must register the property, as
  applicable**"; failure to register is punishable by "**a fine of not less than
  $500 for a first conviction, not to exceed $2,000**." 📄
  [City of Dallas VPR FAQ (PDF)](https://dallascityhall.com/departments/codecompliance/PublishingImages/Pages/Vacant-Property-Registration/Vacant%20Property%20Registration%20-%20Education%20FAQs.pdf)
  Register voluntarily on day one — it is free and it puts you on the code
  officer's contact list instead of on the lien list.
- **The contiguous-lot homestead trap** (§1.2 above). A C1 lot next door to an
  occupied house in the same ownership can be inside the §11.13 homestead
  account. That flips you from 180 days to **2 years** and from a 1-year to a
  2-year limitations bar. **Check DCAD for an HS exemption on the specific
  account number**, and check whether the house next door has the same owner
  name. ✅/📄
- **§34.0101** lets a taxing unit sell certain small or flood-prone parcels to an
  **abutting owner at private sale**, bypassing the auction — relevant if the lot
  you want is a sliver next to someone else's yard, and also a hint that the
  county already views such parcels as auction-unsellable. ✅
  [TC §34.0101](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.0101)

**Realistic all-in beyond the bid** (one $20,000 lot)

| Item | Amount | Source |
|---|---|---|
| Deed processing fee added to the final bid | **$30** | 📄 Dallas County Sheriff FAQ |
| §34.015 written statement | **$10** (per statement, valid 90 days) | 📄 Dallas County Tax Office |
| Deed recording, county clerk | **$25 first page + $4 each additional** | 📄 Dallas County Clerk |
| Post-judgment + prorated current-year taxes | **$500 – $3,000**, get the exact payoff | 📄 dallasact.com; ✅ §33.52(d) |
| Vacant land liability insurance | ~$200–$400/yr 💬 ❓ | not verified |
| Mowing (2–6 cuts/yr, Dallas) | $300–$900/yr 💬 ❓ | not verified |
| Vacant property registration | $0 voluntary, $124 if you slip | 📄 |
| Survey (only if you sell to a retail buyer or replat) | $600–$1,200 💬 ❓ | not verified |
| Quiet-title suit (if the underwriter demands it) | ~$4,500, 6+ months 💬 | repo default; industry figure |

**Time to sell / holding obligations.** 180 days redemption + the §33.54 one-year
bar running concurrently from the same deed-recording date → plan on **~12
months** to a title a normal buyer's title company will look at. A cash
land-buyer or adjacent-owner sale can happen **the day after the redemption
period expires**, and sometimes during it via quitclaim at a deep discount.

**What you may legally do while holding.** Take possession, fence, mow, clear
dumping, post no-trespassing, insure, lease it for parking/storage and **keep the
rents** (§34.21(h) ✅). **Do not build.** Construction cost is not a §34.21(g)(2)
recoverable cost and you lose it entirely on a redemption.

---

## 4. Larger / rural / possibly ag-exempt tract (classes D1, D2, E)

**Pros.** Big adjudged values relative to judgments; ag land carries low carrying
taxes while the exemption lasts; no occupant on raw D1.

**Cons.** ⚠️ **This is the type most likely to hurt a first-timer**, and none of
the harm comes from the bid price.

**Redemption.** 2 years / 25%-50% **only if** an application under ch. 23
subch. C (1-d) or D (1-d-1) "**has been finally approved**" as of when the suit
was filed — §34.21(g)(1). ✅ A tract that *looks* agricultural but never had an
approved application gets **180 days**. Verify on DCAD, do not eyeball the cows.

**The ag traps — this is where the money is lost**

- **Subchapter C (1-d) rollback triggers on a SALE, not just a change of use.**
  §23.46(c): "If land that has been designated for agricultural use in any year
  **is sold** or diverted to a nonagricultural use, **the total amount of
  additional taxes for the three years preceding** the year in which the land is
  sold or diverted **plus interest** at the rate provided for delinquent taxes
  becomes due." §23.46(d): "**A tax lien attaches to the land** on the date the
  sale or change of use occurs to secure payment of the additional tax." ✅
  [TC §23.46](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.23.htm#23.46)
  **A tax sale of 1-d land can hand you a three-year rollback bill plus interest,
  secured by a fresh lien on the land you just bought.**
- **Subchapter D (1-d-1, the common "open-space" appraisal) is safer** — it
  triggers only on change of use. §23.55(a): "**If the use of land** that has
  been appraised as provided by this subchapter **changes**, an additional tax is
  imposed … equal to the difference … **for each of the three years preceding**
  the year in which the change of use occurs…" ✅
  [TC §23.55](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.23.htm#23.55)
  The §23.55(f) exceptions (right-of-way sale, condemnation, transfer to the
  state) **do not** include a tax sale. So *you* trigger it the day you stop
  farming and start developing.
- **You must re-apply.** §23.54(e): "the land is eligible for appraisal under
  this subchapter in subsequent years without a new application **unless the
  ownership of the land changes** or its eligibility ends." ✅ Miss the
  application deadline after your purchase and the tract is taxed at full market
  value — a large, silent carrying-cost increase.
- **Which subchapter applies is a DCAD record fact, not a guess.** Ask DCAD which
  of 1-d or 1-d-1 the account carries. Most Texas ag land is 1-d-1; 1-d is rare
  and the dangerous one.

**Other real costs.** Survey is effectively mandatory on metes-and-bounds tracts
(the tool already flags these). Legal access must be verified — a landlocked
tract's exit is an easement-by-necessity suit. Septic/water feasibility governs
whether it can ever be a homesite.

**Time to sell.** 24 months+ before insurable title on a 2-year property, and
rural land is a slower market than infill lots. **This does not fit a $50k cash
buyer who wants to recycle capital.**

**During redemption.** Mow, fence, keep the ag use going (do NOT change use —
that triggers §23.55 rollback on your watch), lease grazing and keep the income
(§34.21(h)). Do not clear, subdivide, or improve.

---

## 5. Improved single-family residential (class A1)

**The biggest bucket at the Dallas auction — 20 of 31 September listings, median
minimum bid $40,715 against $180,930 adjudged value.** 📄

**Pros**

- **The best equity ratios on the board** (~4.4× median).
- **Rentable during redemption, and you keep the rent.** §34.21(h) ✅. On a
  2-year homestead property this is the strongest cash-flow story of any type:
  ~24 months of rent, and if the owner redeems you *also* collect the 25%/50%
  premium.
- **A redemption is a good outcome, not a bad one.** On a 2-year property
  redeemed in month 13 you earn 50% on bid + taxes + costs. Very few short-term
  instruments pay that.

**Cons**

- **2-year redemption if it was the owner's residence homestead when the suit was
  filed** — and it usually was. Your capital is locked for 24 months.
- **Highest redemption likelihood of any type.** Someone losing a home they live
  in is the most motivated redeemer, and family members often fund it. Plan for
  it; underwrite the deal so that redemption is *acceptable*, not merely
  survivable.
- **Occupancy.** Expect an occupant. Budget the §33.51 writ (20 days post-deed +
  10-day posted warning), plus PC §24.005(b) notice to vacate if there is a
  tenant. ✅
- **Condition risk is unbounded.** You cannot inspect the interior before bidding.
  A $180k adjudged value on a house that has been vacant since a 2021 judgment
  can be a $30k teardown with an open demolition case.
- ⚠️ **Do not renovate during redemption.** §34.21(g)(2)(A)(ii) recovers repairs
  only if "required by a local ordinance or building code or by a lease of the
  property in effect on the date of the sale." ✅ Rehab money is unrecoverable.
  The right play during the window is **secure, insure, minimally repair to code,
  and rent**.

**Costs beyond the bid.** Post-judgment taxes on an improved property are the big
one — an $180k house can carry $4,000–$5,000/yr, and a judgment entered in 2016
(one such listing exists in the current set) means **many years of post-judgment
tax** you inherit. Get the exact number from
[dallasact.com](https://www.dallasact.com/act_webdev/dallas/searchbyproperty.jsp)
before you bid — Dallas County's own FAQ tells you to. 📄 Add
specialty vacant-dwelling insurance (a standard HO policy will not bind on a
vacant, uninspected, tax-sale house) ❓, utilities to prevent freeze damage, and
the writ-of-possession cost.

**Rental-class nuance the tool currently over-flags.** The repo's
`LONG_REDEMPTION_CLASSES` treats all class A as potentially 2-year. Correct as a
screen, but **an A1 that was a rental or already vacant when the suit was filed
is a 180-day property**. That is a materially better deal at the same price, and
the DCAD exemption history is how you tell. ✅

**Time to sell.** 24 months to insurable title on a homestead property; ~12 on a
rental. Cash-buyer wholesale exit available earlier at a discount.

---

## 6. Commercial real property (classes F1, F2)

Not present in the September `SALE` set; present in the `FUTURE SALE` pool. 📄

**Pros.** 180-day redemption (commercial is not a residence homestead) ✅.
Low redemption likelihood — the owner who let a commercial building go to
judgment is usually an entity that has written it off. Occasionally very large
adjudged-value-to-judgment spreads.

**Cons — mostly disqualifying at your size**

- ⚠️ **Environmental liability is the deal-killer.** CERCLA/state cleanup
  exposure on former gas stations, dry cleaners, auto shops, and light industrial
  is not extinguished by a tax deed. A Phase I ESA costs more than some of these
  lots and a Phase II costs multiples of your entire budget. The tool's checklist
  already flags this (`CHECKLIST.md` §6). **At a $50k cap, do not buy F1/F2
  with any industrial or fuel-storage history.**
- **ADA and building-code retrofit** obligations on change of use.
- **Existing leases survive** — §34.21(g)(2)(A)(ii) even contemplates "a lease of
  the property in effect on the date of the sale." ✅ You inherit tenants with
  whatever rent and terms the prior owner signed.
- **No retail exit.** Commercial buyers are almost universally financed, and
  financed buyers cannot close without title insurance (§1.5). Your exit is
  another cash investor.
- **Post-judgment taxes on commercial are large** and often the reason the
  property is at auction.

**Verdict for you:** skip, unless it is a small unimproved commercial-zoned lot
with clean history, in which case treat it as a vacant lot with better zoning.

---

## 7. Multifamily residential (class B)

One B1 listing in September: minimum bid $14,499 against $282,630 adjudged value.
📄 That spread is not a gift — it is a signal to read the judgment very carefully.

**Redemption.** 180 days **unless** the owner occupied a unit as a residence
homestead when the suit was filed, in which case the §11.13 test can pull the
whole account into the 2-year window (§11.13(j)(1) covers "a separately secured
and occupied portion of a structure"). ✅ Check the DCAD exemption.

**Pros.** Rent during redemption and keep it (§34.21(h)) — with multiple units
this is the best in-window yield available. Low redemption likelihood if the
owner is an entity.

**Cons.** Multiple tenancies to evict or inherit; §33.51(b) makes the writ
subject to PC §24.005(b) tenant notice **per unit** ✅. Code-enforcement history
on distressed Dallas multifamily is often extensive, and LGC §214.001 repair/
demolition liens are "privileged … subordinate only to tax liens" ✅ — they
survive if the city was not joined. Deferred maintenance on a distressed
fourplex routinely exceeds your entire cash cap.

**Verdict:** a real opportunity, but it is an operating business, not a passive
hold. Only if you have a contractor and a property manager already.

---

## 8. Condominium

Condos generally appear in the feed as class A, not as a separate class, so the
tool's class-based screen will not isolate them — **read the legal description
for "UNIT" and a declaration reference.**

**Redemption.** 180 days unless owner-occupied homestead → 2 years. ✅

**⚠️ The condo-specific rule almost nobody knows**

> **PC §82.113(l)** "Foreclosure of a tax lien attaching against a unit under
> Chapter 32, Tax Code, **does not discharge the association's lien for
> assessments** under this section or under a declaration **for amounts becoming
> due to the association after the date of foreclosure of the tax lien**." ✅
> [PC §82.113](https://statutes.capitol.texas.gov/Docs/PR/htm/PR.82.htm#82.113)

So from the moment you own the unit, assessments accrue against you and are
secured by the association's lien — and **§82.113(d)-(e) give the association a
power of sale and the right to foreclose nonjudicially under PC §51.002.** ✅
An association can foreclose you out of a unit you are still waiting to redeem
out of. If it does, PC §82.113(g) gives you only a **90-day** redemption.

**Pre-sale assessments are usually gone**, though — §32.05(d) extinguishes them
if the association either was joined via a recorded notice of lien or had no
recorded notice of lien at all. ✅ And §32.05(e) says the declaration alone "does
not, by itself, constitute actual or constructive notice to a taxing unit of a
lien." ✅ The residual risk is the narrow case: recorded lien notice, association
not joined.

**Good news for your cost recovery:** HOA/condo dues you pay **are** a
recoverable "cost" on redemption — §34.21(g)(2)(A)(iv), "dues or assessments for
maintenance paid to a property owners' association under a recorded restrictive
covenant to which the property is subject." ✅

**Costs.** Monthly assessments are a hard, non-negotiable carry from day one. A
$300/mo HOA on a 2-year homestead condo is **$7,200** of carry — 14% of your
entire cash cap. Special assessments (roof, foundation, plumbing) are the tail
risk. Ask the association for a resale certificate and the reserve study before
bidding.

**Verdict:** buy only with the assessment amount, delinquency history, and any
pending special assessment **in hand**, and only if the dues carry through the
full redemption period fits in your budget.

---

## 9. Mobile / manufactured home (class M1)

**⚠️ The most likely way for a first-time bidder to buy nothing at all.**

**The core problem: it may not be real property.** A manufactured home is
personal property unless the owner made and *perfected* a real-property election:

> **OC §1201.2055(e)** "A real property election for a manufactured home is **not
> considered to be perfected** until a copy of the statement of ownership has
> been filed [in the county real property records] and the department and the
> chief appraiser … have been notified of the filing…"
> **§1201.2055(g)** "After a real property election is perfected …: (1) the home
> is considered to be **real property for all purposes**…" ✅
> [OC §1201.2055](https://statutes.capitol.texas.gov/Docs/OC/htm/OC.1201.htm#1201.2055)

And the tax code follows:

> **TC §32.014(a)** "If the owner … has elected to treat the home as real
> property under Section 25.08, the tax lien shall be attached to the land…"
> **(b)** "If the owner … **does not elect** to treat the home as real property
> …, the tax lien on the manufactured home **does not attach to the land**." ✅
> [TC §32.014](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.32.htm#32.014)

**So:** if you buy "the land" at a real-property tax sale and the home was never
converted, **the home is not yours** — it belongs to whoever holds the TDHCA
statement of ownership, and they can move it. Conversely, a foreclosure on the
home as personal property does not give you the land under it.

**Even if you do acquire it, you need TDHCA to retitle it.** OC §1201.206(g)
requires, for a used home, "a statement from the tax assessor-collector … that,
with respect to each January 1 occurring in the **18-month period preceding the
date of the sale**, there are **no perfected and enforceable tax liens** on the
manufactured home that have not been extinguished and canceled in accordance with
Section 32.015, Tax Code, or personal property taxes due." ✅ TDHCA may issue a
new statement of ownership to a foreclosure-sale purchaser "for a foreclosed
constitutional or statutory lien, if the person entitled to the lien files an
affidavit showing the creation of the lien and the resulting divestiture of title
according to law" (OC §1201.212(b)(2)). ✅ That is a paperwork project, not a
formality.

**Also:** manufactured-home tax liens are perfected only by filing with TDHCA
(OC §1201.219(d) ✅), so a county deed-records search will **not** show them.
Search the TDHCA Manufactured Housing Division records separately.

**Redemption.** §11.13(j)(1) expressly includes "a structure (**including a mobile
home**)" ✅ — so an owner-occupied MH on owned land is a 2-year homestead
property.

**Verdict:** avoid unless you have confirmed (a) a perfected real-property
election in the county real property records, (b) the TDHCA lien search is clean,
and (c) the home is physically still there. The tool already flags class M1 for
exactly this reason (`CHECKLIST.md` §4).

---

## 10. Mineral interest (class G)

**Redemption is always 2 years, no exceptions.** §34.21(a) singles it out:
"…**or the owner of a mineral interest** sold at a tax sale to a purchaser other
than a taxing unit, may redeem … on or before the **second anniversary**…" ✅
This is independent of homestead or ag status.

**But §33.54 limitations is only 1 year** for a mineral interest, because a
mineral interest is neither a residence homestead nor ch. 23 ag land. ✅ So the
redemption period is *longer* than the limitations period — the opposite of every
other type. Your binding constraint is the 2-year redemption.

**Pros.** Tiny minimum bids. No mowing, no insurance, no code enforcement, no
occupant, no municipal liens. Zero carrying cost beyond the ad valorem tax on
producing minerals.

**Cons.**

- **No surface rights.** You cannot go stand on it or do anything with it.
- **Valuation is opaque.** A non-producing mineral interest has essentially no
  liquid market. A producing one is valued off a decline curve you cannot build
  from public data.
- **Nothing to "do" during redemption** — none of the §34.21(g)(2)(A) cost
  categories apply, so your only return is the bid plus premium if redeemed.
- **Exit is a specialist buyer**, not a retail market.
- **Dallas County has very few** — none in the current `SALE` set. 📄

**Verdict:** a lottery ticket, not a strategy. Fine as a $500–$2,000 flyer once
you understand the mechanics; not a place for $50k.

---

## 11. Undivided fractional interest

**What you are buying:** the delinquent cotenant's fraction — e.g., a 1/6 heirs'
interest. You become a tenant in common with strangers, usually family members of
the deceased owner.

**Redemption** follows the underlying property's character (2 years if it was the
homestead of the defendant cotenant, 180 days otherwise). ✅

**⚠️ The rule that changes the whole calculus: the Texas Uniform Partition of
Heirs' Property Act, PC ch. 23A.** ✅
[PC ch. 23A](https://statutes.capitol.texas.gov/Docs/PR/htm/PR.23A.htm)

- §23A.003(a): "In an action to partition real property under Chapter 23, **the
  court shall determine whether the property is heirs' property**. If the court
  determines that the property is heirs' property, the property **must** be
  partitioned under this chapter unless all of the cotenants otherwise agree."
- §23A.002(5) defines "heirs' property" as tenancy-in-common where "one or more
  of the cotenants acquired title from a relative" and (among other tests) "20
  percent or more of the interests are held by cotenants who are relatives."
- §23A.006 requires a **court-ordered appraisal** of fair market value.
- §23A.007 gives the **other cotenants a buyout right**: they "may buy all the
  interests of the cotenants that requested partition by sale" — at the
  court-determined value.
- §23A.010: if a sale is ordered, "the sale **must be an open-market sale**"
  unless the court finds sealed bids or auction more advantageous.

**Practical translation:** your exit is a partition suit in which the family gets
first refusal to buy you out at appraised value. That is not necessarily a bad
outcome — appraised value on a fraction you bought for pennies can be a good
multiple — but it is **a litigated, multi-year, attorney-fee-heavy exit** with no
control over timing.

**Also:** you cannot exclude your cotenants from possession, so "take possession
and rent it" is not available to you the way it is on a whole interest. And the
unserved-cotenant problem in §33.54(b) is at its worst here. ✅

**Verdict:** the tool already flags these. **Skip them.** The legal cost of the
exit routinely exceeds a $50k budget's tolerance.

---

## 12. Struck-off / county resale inventory

**78 properties, 64 of them vacant lots. This is the most under-appreciated
opportunity on the list for your specific situation, and the one where the rules
are most different.** 📄

**How it works.** When no bid covers the judgment, §34.01(j) requires the officer
to "bid the property off to the taxing unit that requested the order of sale …
for the aggregate amount of the judgment against the property **or for the market
value of the property as specified in the judgment, whichever is less**." ✅
Dallas County then holds it as trustee and resells it — in Dallas, by **sealed
bid through the Public Works Property Division**, under §34.05 and the County
Code's Tax Foreclosure Resale Policy. 📄

**The rule that makes this interesting: the price is negotiable below the
judgment.**

> **§34.05(h)** "In lieu of a sale pursuant to Subsections (c) and (d) …, the
> taxing unit that purchased the property may sell the property **at a private
> sale**. Consent of each taxing unit entitled to receive proceeds … is not
> required. Property sold under this subsection may not be sold for an amount
> that is less than the lesser of: (1) the market value specified in the
> judgment…; or (2) the total amount of the judgments against the property."
>
> **§34.05(i)** "…the taxing unit that purchased the property may sell the
> property at a private sale **for an amount less than required under Subsection
> (h) … with the consent of each taxing unit** entitled to receive proceeds of
> the sale."
>
> **§34.05(b)** "Property sold pursuant to Subsections (c) and (d) … **may be
> sold for any amount**." ✅
> [TC §34.05](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm#34.05)

Given that the median struck-off C1 lot has a **$38,937 minimum bid against a
$35,000 adjudged value** 📄, §34.05(i) is precisely the mechanism for a
below-judgment offer. Contact the Property Division (**214-653-6400**) 📄 and ask
to be added to the notification list.

**The redemption rule is completely different — and usually in your favor.**

> **§34.05(a)** "…The sale is subject to any right of redemption of the former
> owner. **The redemption period begins on the date the deed to the taxing unit
> is filed for record.**" ✅

So the clock started when **Dallas County** recorded its deed, possibly years
ago. In the current struck-off set, judgment dates run back to **2014**. 📄
**Many of these properties are already past redemption on the day you buy them.**
That eliminates the single biggest disadvantage of a tax sale.

Note the trap for the *homestead* struck-off properties: **§34.21(c)** restarts
nothing but does say the owner "may redeem … on or before the second anniversary
of the date on which the taxing unit files for record the deed from the sheriff
or constable **by paying the person who purchased the property from the taxing
unit** the amount the purchaser paid … plus a redemption premium of 25 percent …
or 50 percent…" ✅ — so if you buy a homestead-origin struck-off property inside
its window, the redeeming owner pays *you*, at *your* price. That is a good
outcome.

**§34.05(f) gives you a second, shorter shield:** "An action attacking the
validity of a resale of property pursuant to this section may not be instituted
after the expiration of **one year after the date of the resale**." ✅

**Mechanics and costs (Dallas-specific, all 📄 from the county's resale FAQ)**

- Bids are **sealed**, solicited at irregular intervals — "There is no regularly
  scheduled time to accept bids."
- After bid opening, "**six to eight weeks**" to Commissioners Court approval.
- The deposit **applies to the purchase price**; if you win, "**the full balance
  is due within 30 days**" — much gentler than the auction's same-day wire.
- **No refunds after acceptance:** "If the decision to cancel occurs after formal
  acceptance by Dallas County … the deposit cannot be refunded."
- The conveyance is a **Quitclaim Deed** conveying "the right, title, and interest
  acquired or held by each taxing unit that was a party to the judgment," "subject
  to any remaining right of redemption at the time of the sale."
- **Post-sale maintenance liens are cleaned up from the proceeds:** "Maintenance
  costs or liens which were incurred after the Sheriff's sale are paid from the
  proceeds of the resale … and should be extinguished."
- **But mid-period liens are not guaranteed:** "Liens and/or costs during the time
  period between those included in the Judgment and the Sheriff's Sale date may be
  handled differently according to location since each city is self-governing."
- "**It is the purchaser's sole obligation to check with the taxing entities for
  information related to liens.**"

**Cons.** Long-dead judgments mean the adjudged value is badly stale (the tool
already flags judgments older than 3 years). Vacant lots that failed to sell at
auction *for a reason* — the reason is usually that the lot is unbuildable.
Timeline is slow and unpredictable. But you get **30 days to fund**, a
**negotiable price**, and often **no redemption exposure at all**.

**Verdict: this deserves as much of your attention as the live auction.**

---

## 13. "Future sale" listings

**These are not purchasable.** LGBS status: `Available for Future Sale` — a
judgment has been entered but no sale date is posted. 423 of the 532 Dallas
records. Judgment dates in this pool run back to **2013**. 📄

**What they are actually good for:**

1. **A pipeline.** These are the properties that will hit the auction over the
   next 1–24 months. Doing DCAD, zoning, flood, and lien diligence *now*, before
   the sale is posted, is how you win a small auction with 23 lots.
2. **A read on the judgment's age.** A 2013 judgment still unsold in 2026 means
   the taxing units have repeatedly declined to spend the money to post it. When
   it finally sells, post-judgment taxes will be **13 years deep** and may exceed
   the property's value. §33.55: "A judgment for delinquent taxes does not affect
   the accrual after the date of the judgment of penalties and interest." ✅
3. **A source of underwater flags.** In the sample I pulled, a C1 with an $8,320
   adjudged value carried a **$16,040** minimum bid. 📄 Those never clear; they go
   struck-off and become §34.05(i) negotiations.

⚠️ **Never treat a `FUTURE SALE` minimum bid as your cost basis.** It is frozen at
judgment and grows every month under §33.55.

---

## 14. Rules a first-time bidder may not know

**Before you can bid or take a deed**

1. **§34.015 written statement ("bidder certificate").** No deed issues without
   it. §34.015(b): "The officer **may not execute or deliver a deed** to the
   purchaser … unless the purchaser exhibits … an unexpired written statement …
   showing that: (1) there are **no delinquent taxes owed by the person to that
   county**; and (2) for each school district or municipality having territory in
   the county there are **no known or reported delinquent ad valorem taxes**…" ✅
   §34.015(k): "A statement **expires on the 90th day** after the date of
   issuance." ✅
   Dallas mechanics: notarized request + **$10** check to John R. Ames, Tax
   Assessor/Collector, Attn: Special Inventory, 500 Elm St Ste 3300; "allow 3-5
   business days"; and — **the deadline everyone misses** — "The certified Written
   Statement form must be submitted to the Dallas County Sheriff's Office **via
   fax 214-761-1391 at least 2 business days before the day of the sale**."
   "**Sheriff's Deed will NOT be issued without a valid Written Statement on
   file.**" 📄
   [Dallas County instructions + form (PDF)](https://www.dallascounty.org/Assets/uploads/docs/tax/certificates/Bidder-Certif-Language-on-Real-Auction-Website-and-Request-for-Written-Statement.pdf)
   ⚠️ **§34.015(n): "A person who knowingly violates this section commits an
   offense. An offense under this subsection is a Class B misdemeanor."** ✅
   Do not have someone else bid for you to dodge this.
2. **You cannot buy in someone else's name.** §34.015(b): "An officer … **may not
   execute a deed in the name of or deliver a deed to any person other than the
   person who was the successful bidder**." ✅ (Note the tension with §34.01(m),
   which allows a deed "to any other person whom the purchaser may specify";
   §34.015(o) resolves it: "To the extent of a conflict between this section and
   any other law, **this section controls**." ✅)
3. **If you win and never produce the statement, it becomes public.**
   §34.015(k-1): after six months the officer's return is filed and recorded and
   "indexed and cross-indexed in the name of the successful bidder," and the CAD
   "**may list the successful bidder in the appraisal records … as the owner**"
   — i.e., you can end up on the tax roll for a property you never got a deed to. ✅
4. **Bidder registration** may also be required separately under §34.011 if the
   commissioners court adopted it. ✅

**Auction-day mechanics (Dallas)**

5. Dallas conducts the sale as an **online auction** under §34.01(a-1), authorized
   by a Commissioners Court resolution of **December 15, 2020**, recorded as
   instrument **202000365988** in the Official Real Property Records. 📄 (via the
   LGBS sale-location text)
6. **First Tuesday, 9:00 a.m. CT, closing 4:00 p.m. CT.** §34.01(r-2): an online
   sale "may begin at any time and **must conclude at 4 p.m. on the first
   Tuesday** of a month or, if the first Tuesday occurs on January 1 or July 4,
   at 4 p.m. on the first Wednesday." ✅ Dallas: "All sales will cease at 4:00
   p.m. CT … and any sales not completed may be **reposted for a future date**." 📄
7. **Payments are by wire transfer only**, and "**A deed fee of $30.00 will also
   be added to the final bid** for processing the property's deed." 📄
   [Dallas County Sheriff FAQ](https://www.dallascounty.org/departments/sheriff/how-do-i/)
8. **Free monthly bidder training webinars**, pre-register at **(877) 361-7325**.
   Dallas's own listing says bidders "are highly encouraged to register and
   attend at least one training to become familiar with the software, bidder
   requirements, and **deposit and payment deadlines**." 📄 **Do this before your
   first sale** — the deposit percentage and the post-sale payment window are set
   by RealAuction's site rules, which I could not retrieve (see §16). 💬 Widely
   reported as **5% of your anticipated maximum bid** with the **balance due
   within 24 hours** or the deposit is forfeited — **verify on the training call,
   do not rely on this.** ❓
9. **Notices of sale run in the *Daily Commercial Record*** the month before. 📄
   Good cross-check that a sale is actually going forward — 8 of 31 September
   listings are already marked `Cancelled`. 📄

**The deed you get**

10. ⚠️ **Correction to a common belief: §34.01(n) does not say the deed is
    "without warranty."** It says the deed "**vests good and perfect title … to
    the interest owned by the defendant**," subject to redemption, pre-existing
    recorded restrictive covenants and the liens arising under them, and
    pre-existing recorded easements — and that it "**may be impeached only for
    fraud**." ✅ The practical effect is the same as a no-warranty conveyance
    (you get only what the defendant had, with no covenants of title from anyone),
    but the statutory basis is §34.01(n)'s *"interest owned by the defendant"*
    language, not a warranty disclaimer. On **struck-off resales** Dallas County
    does execute a literal **Quitclaim Deed**. 📄
11. **Record it immediately.** Everything runs from the recording date: the
    180-day/2-year redemption (§34.21(a),(e)), the §33.54 limitations bar, and the
    §33.51 writ-of-possession 20-day wait. Recording cost at the Dallas County
    Clerk: **$25 first page, $4 each additional page**. 📄
    [Dallas County Clerk fees](https://www.dallascounty.org/government/county-clerk/recording/fees-payment.php)

**Redemption mechanics — how the owner actually pays you**

12. **The owner normally pays you directly**, in the amounts set by §34.21(a) or
    (e). ✅
13. **But the owner can go around you.** §34.21(f): the owner may redeem "by
    paying the required amount … **to the assessor-collector for the county** in
    which the property was sold," on an affidavit stating the redemption period
    has not expired **and** that the owner made diligent search and could not find
    you, **or that you are not a resident of the county, or that you and the owner
    cannot agree on the amount, or that you refuse to give a quitclaim deed.** ✅
    §34.21(f-1): "An assessor-collector who receives an affidavit and payment …
    **shall accept that the assertions set out in the affidavit are true and
    correct** … The receipt, when recorded, **is notice to all persons that the
    property described has been redeemed**." ✅
    ⚠️ **Two operational consequences:** (a) if you are not a Dallas County
    resident, the owner has an automatic route to the tax office and you are
    reduced to collecting from them; (b) **haggling over the amount is itself a
    statutory ground** for the owner to bypass you. Answer the §34.21(i)
    itemization request promptly and accurately.
14. **The owner cannot sell you their redemption right — and cannot sell it to an
    investor either.** §34.21(l): "An owner of real property who is entitled to
    redeem … **may not transfer the owner's right of redemption to another
    person. Any instrument purporting to transfer the owner's right of redemption
    is void.**" ✅ (2019 amendment.) This kills the "buy the redemption right from
    the former owner" play in both directions.
15. **Redemption does not require perfect title in the redeemer.** §34.22(a): a
    person is entitled to redeem "if he had title … **or he was in possession of
    the property in person or by tenant**" at suit or at sale, and "**A defect in
    the chain of title to the property does not defeat an offer to redeem.**" ✅
    So a squatting heir with a messy title can still redeem you out.

**Excess proceeds**

16. If your bid exceeds the judgment and costs, the surplus goes to the court
    clerk (§34.02(d)) ✅ and is held "**for a period of two years after the date
    of the sale**" (§34.03(a)(2)) ✅. Claims are made by petition "**before the
    second anniversary of the date of the sale**" (§34.04(a)) ✅, paid in the
    §34.04(c) priority order: void-sale purchasers → taxing units for
    post-judgment/omitted taxes → **other lienholders** → taxing units for
    unsatisfied judgment amounts → former owners. ✅
    ⚠️ **Read that third priority again.** Overbidding on a property with
    surviving lienholders funds *them*, not you. And §34.04(d): "**Interest or
    costs may not be allowed under this section.**" ✅ There is no upside to
    overbidding — bid the property, not the auction.
17. §34.04(c-1) blocks post-judgment "former owners" (deed recorded after the
    judgment) from claiming excess proceeds — which is why deed-flipping schemes
    against distressed owners target the redemption right instead, and why §34.21(l)
    exists. ✅

**Other genuinely surprising items**

18. **Challenging a bad sale costs money up front.** §34.08(a): a person may not
    commence an action challenging a tax sale's validity unless they "**deposit
    into the registry of the court an amount equal to the amount of the delinquent
    taxes, penalties, and interest specified in the judgment** … plus all costs of
    the tax sale," or file an affidavit of inability to pay. ✅ This is a shield
    for you — most challengers cannot fund it.
19. **The judgment may split the property.** §34.01(i) lets the owner, up to seven
    days before the sale, request that the property "**be divided and that only as
    many portions be sold as necessary**" — up to four portions. ✅ Read the notice
    of sale carefully; you may be bidding on a strip, not the whole parcel.
20. **A bid accepted is final on sufficiency — expressly for seizure sales and
    resales.** §34.01(o) (property seized under subch. E, ch. 33) and §34.05(d)
    (taxing-unit resales) both provide that "The acceptance of a bid by the
    officer … is **conclusive and binding on the question of its sufficiency**,"
    with an action to set the sale aside barred except by a participating taxing
    unit, "before the first anniversary of the date of the sale, on the grounds of
    fraud or collusion." ✅ ⚠️ Note the ordinary §34.01 judgment sale has **no
    identically worded** sufficiency clause — its protection comes from §34.01(n)
    ("may be impeached only for fraud"), §34.08, and §33.54. Practically the same
    result; do not cite §34.01(o) for a plain auction sale. Dallas: "**All sales
    are final**, so please do your research on the properties prior to bidding." 📄
21. **Post-judgment taxes are not just "extra" — they compound.** §33.55: "A
    judgment for delinquent taxes **does not affect the accrual after the date of
    the judgment of penalties and interest**." ✅ Dallas County defines them as
    "Taxes, penalties and interest that accrue against a property for tax years
    that become due/delinquent after the date of the judgment and up to the date
    the property is sold." 📄 Get the number from
    [dallasact.com](https://www.dallasact.com/act_webdev/dallas/searchbyproperty.jsp)
    before you bid, per the county's own instruction. 📄
22. **After the sale the tax office record lags.** Dallas: "After the property is
    sold, instructions are provided to the Tax Assessor/Collector for the discharge
    of the delinquent-years taxes that were … included in the Final Judgment. Once
    completed, the Tax Office website **should reflect only the post judgment year
    taxes** … and the pro-rata current year taxes." 📄 Do not panic-pay the
    pre-judgment years.
23. **A bankruptcy filing by the owner voids the sale** via the automatic stay.
    Not a tax-code rule, but the single fastest way to lose a deal after you have
    wired the money. Check PACER on finalists. 💬
24. **Dallas County's own list is where the struck-off inventory lives**, updated
    irregularly:
    [Public Works Property Division](https://www.dallascounty.org/department/pubworks/property-division.php). 📄

---

## 15. What this means for a $50k cash buyer

Ranked best to worst **for your situation specifically** — one buyer, ~$50k cash
per property, first time out, wants capital back rather than a portfolio.

| # | Type | One-line reason |
|---|---|---|
| **1** | **Struck-off vacant lot (C1) bought via §34.05 sealed bid** | Redemption clock usually already expired, price is negotiable below judgment under §34.05(i), and you get **30 days to fund** instead of a same-day wire — the lowest-risk way to learn this business. |
| **2** | **Auction vacant platted city lot (C1), verified buildable** | 180 days / 25% max, no occupant, no structure to insure, median $18k min bid on $51k value, and the ~12-month path to insurable title is the shortest of any auction type. |
| **3** | **Improved single-family that was a RENTAL or vacant when the suit was filed** | Same 180-day/1-year clock as a lot, but with rentable cash flow you keep under §34.21(h) and a much bigger equity spread — you just have to confirm no homestead exemption at suit date on DCAD. |
| **4** | **Improved single-family that WAS the homestead** | Excellent economics *if* redemption happens (25%→50% premium plus 24 months of rent you keep), but it locks your only $50k for two years and redemption is most likely here — buy it as a note, not as a flip. |
| **5** | **Vacant lot contiguous to an occupied home in the same ownership** | Fine asset, but the §11.13 homestead question can silently convert it to a 2-year hold; only bid if DCAD shows no HS exemption on that account. |
| **6** | **Multifamily (B)** | Real spreads and the best in-window rent, but it is an operating business with per-unit evictions and deferred maintenance that will eat your whole cap. |
| **7** | **Condominium** | The 180-day clock is fine, but PC §82.113(l) means assessments accrue against you from day one and the association can nonjudicially foreclose you out mid-hold. |
| **8** | **Commercial (F1/F2)** | Environmental diligence alone costs more than your position, and every realistic buyer is financed, so you cannot exit until title is insurable. |
| **9** | **Larger / rural / ag tract** | §23.46(c) rollback can trigger **on the sale itself** for 1-d land, you must re-apply for the exemption, and rural land is the slowest exit in Texas. |
| **10** | **Mobile / manufactured home** | You may buy land without the home, or a home you cannot retitle; TDHCA liens do not appear in a county deed search. |
| **11** | **Mineral interest** | 2-year redemption with no surface rights, no recoverable costs, no carrying benefit, and no liquid exit — a flyer, not a position. |
| **12** | **Undivided fractional interest** | Your exit is a PC ch. 23A partition suit where the family buys you out on the court's schedule; legal fees can exceed the whole position. |
| **—** | **"Future sale"** | Not buyable. Use it as a 1–24 month pipeline to pre-diligence, and as a warning label: judgments from 2013 carry a decade of compounding post-judgment tax. |

**The one-paragraph version.** Your vacant-lot instinct is correct and the statute
backs it — 180 days at 25% instead of 2 years at 50%, no occupant, no writ, no
structure to insure, and a 1-year rather than 2-year §33.54 bar. Sharpen it two
ways. First, **check DCAD for a homestead exemption on the specific account**
before assuming 180 days, because §34.21(g)(4) → §11.13(j)(1) can pull a
contiguous lot into a 2-year hold. Second, **spend as much time on the 78
struck-off lots as on the 23 auction properties** — §34.05(i) lets Dallas County
sell them below judgment, the redemption clock ran from the county's deed years
ago, and you get 30 days to fund. And whatever you buy: **record the deed the same
week, keep an itemized §34.21(g)(2) cost ledger from day one so you can answer a
§34.21(i) request within ten days, and do not put a single dollar of improvement
into anything until the redemption period has expired.**

---

## 16. What I could NOT verify from a primary source

Listed explicitly, per the research brief. Do not treat these as established.

1. **RealAuction deposit percentage and post-sale payment deadline.**
   `dallas.texas.sheriffsaleauctions.com` returns HTTP 403 to automated requests
   on every FAQ, About, Agreement, and Bidder-Letter page; only the login and
   auction-calendar pages are reachable. Dallas County's own site confirms the
   platform, the first-Tuesday/9 a.m. CT timing, wire-transfer-only payment, and
   the $30 deed fee, but **not** the deposit rule. The commonly cited "5% of
   anticipated maximum bid, balance due within 24 hours or deposit forfeited"
   comes from third-party investor material. **Confirm on the free training
   webinar, (877) 361-7325, before your first sale.**
2. **Title insurance underwriting standards for Texas tax-sale titles.** I found
   no primary Texas Department of Insurance rule or Basic Manual procedural rule
   governing when an underwriter will insure a tax deed. Dallas County itself says
   only that "underwriting practices vary from one company to the next." The claim
   that "most underwriters require the limitations period to run plus a quiet-title
   judgment" is attorney/industry commentary. **Call two underwriters directly.**
3. **Quiet-title cost and duration** ("~$4,500, 6+ months"). Industry figure and
   the repo's own default; not from a primary source.
4. **Vacant-land and vacant-dwelling insurance premiums**, mowing service costs,
   and survey costs. Market prices; get quotes.
5. **Redemption rates by property type.** No published Texas statistics found. The
   "redemption likelihood" column in §2 is reasoning from economics and incentives,
   not data. The tool's redemption-likelihood score should be understood the same
   way.
6. **How courts reconcile §33.54's undefined "residence homestead" with
   §34.21(g)(4)'s cross-reference to §11.13.** §34.21 defines the term; §33.54
   does not. I found no statutory reconciliation and did not survey case law.
   **Assume the longer of the two periods.**
7. **Dallas City Code §18-18** (the mowing-lien charge and administrative-fee
   provision) — `codelibrary.amlegal.com` returns 403 to automated requests. The
   state-law authority (H&SC §342.007, 10% interest, lien on filing with the
   county clerk) **is** verified; the City of Dallas's specific charge schedule is
   not.
8. **Whether the current Dallas judgments actually joined the IRS, the city, and
   all lienholders** on any given property. This is per-property and can only be
   answered by reading the judgment and the service list in the Dallas County
   courts portal using the `cause_nbr` the tool already carries. **This is the
   single highest-value manual step before any bid.**

---

### Primary sources used

- [Tex. Tax Code ch. 34](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.34.htm) —
  §34.01, §34.0101, §34.011, §34.015, §34.02, §34.03, §34.04, §34.05, §34.08,
  §34.21, §34.22
- [Tex. Tax Code ch. 33](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.33.htm) —
  §33.43, §33.44, §33.445, §33.48, §33.51, §33.52, §33.54, §33.55
- [Tex. Tax Code ch. 32](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.32.htm) —
  §32.01, §32.014, §32.015, §32.05
- [Tex. Tax Code ch. 23](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.23.htm) —
  subch. C (§23.46), subch. D (§23.51, §23.54, §23.55)
- [Tex. Tax Code §11.13](https://statutes.capitol.texas.gov/Docs/TX/htm/TX.11.htm#11.13)
- [Tex. Const. art. XVI §§50–51](https://statutes.capitol.texas.gov/Docs/CN/htm/CN.16.htm)
- [Tex. Prop. Code §41.002](https://statutes.capitol.texas.gov/Docs/PR/htm/PR.41.htm#41.002),
  [ch. 23A (UPHPA)](https://statutes.capitol.texas.gov/Docs/PR/htm/PR.23A.htm),
  [§82.113](https://statutes.capitol.texas.gov/Docs/PR/htm/PR.82.htm#82.113)
- [Tex. Occ. Code ch. 1201](https://statutes.capitol.texas.gov/Docs/OC/htm/OC.1201.htm) —
  §1201.2055, §1201.206, §1201.212, §1201.219
- [Tex. Local Gov't Code §214.001](https://statutes.capitol.texas.gov/Docs/LG/htm/LG.214.htm#214.001);
  [Tex. Health & Safety Code §342.007](https://statutes.capitol.texas.gov/Docs/HS/htm/HS.342.htm#342.007)
- [26 U.S.C. §7425](https://www.law.cornell.edu/uscode/text/26/7425);
  [28 U.S.C. §2410](https://www.law.cornell.edu/uscode/text/28/2410)
- [Dallas County Tax Office — §34.015 written statement instructions & form (PDF)](https://www.dallascounty.org/Assets/uploads/docs/tax/certificates/Bidder-Certif-Language-on-Real-Auction-Website-and-Request-for-Written-Statement.pdf);
  [Certificates page](https://www.dallascounty.org/departments/tax/certificates.php);
  [Sheriff's Sales / Tax Foreclosure Resales](https://www.dallascounty.org/departments/tax/sheriff-sales.php)
- [Dallas County Public Works — Tax Foreclosure Resale FAQ, updated 6/25/2024 (PDF)](https://www.dallascounty.org/Assets/uploads/docs/public-works/TaxFCResaleFAQ_2024_Bids.pdf);
  [Property Division](https://www.dallascounty.org/department/pubworks/property-division.php)
- [Dallas County Sheriff FAQ](https://www.dallascounty.org/departments/sheriff/how-do-i/);
  [County Clerk recording fees](https://www.dallascounty.org/government/county-clerk/recording/fees-payment.php)
- [City of Dallas Vacant Property Registration FAQ (PDF)](https://dallascityhall.com/departments/codecompliance/PublishingImages/Pages/Vacant-Property-Registration/Vacant%20Property%20Registration%20-%20Education%20FAQs.pdf)
- LGBS tax-sale API, `taxsales.lgbs.com/api/property_sales/` — Dallas County
  listing and detail records, pulled 2026-08-16
- [dallas.texas.sheriffsaleauctions.com](https://dallas.texas.sheriffsaleauctions.com)
  (auction calendar only; FAQ/rules pages not retrievable)

Secondary/commentary consulted and marked as such: general Texas real-estate
attorney and title-industry material on quiet-title cost and title-insurance
availability. **None of it is the sole support for any legal rule stated above.**
