"""Underwriting rules for Texas tax-foreclosure sales.

Statutory grounding (verify against current law before bidding):
  - Tex. Tax Code §34.01  — sheriff/constable sale, deed WITHOUT warranty
  - Tex. Tax Code §34.015 — bidder must present county "written statement"
                            (no delinquent taxes owed) to receive a deed
  - Tex. Tax Code §34.21  — right of redemption:
        * 2 YEARS  if the property was the owner's residence homestead,
          land qualified for agricultural use, or a mineral interest
        * 180 DAYS for everything else
        Redemption premium owed to buyer: 25% of purchase price in year 1,
        50% in year 2 (homestead/ag/mineral), 25% within the 180-day window.
  - Tex. Tax Code §34.05  — resale of property struck off to the taxing units:
                            the §34.21 redemption period runs from the date the
                            TAXING UNIT's deed was filed, and §34.05(i) lets the
                            units accept less than the judgment amount.
  - Tex. Tax Code §33.54  — limitation on actions attacking the sale: 1 year
                            from the purchaser's deed being filed, 2 years if
                            the property was homestead or ag when the tax suit
                            was filed. Title insurance generally waits this out.
  - Tex. Tax Code §33.51  — writ of possession against occupants
  - 26 U.S.C. §7425       — IRS liens: federal 120-day redemption right;
                            an IRS lien survives unless the IRS was noticed
                            25+ days before the sale.

Class codes are Texas PTAD state classification codes (A = single-family,
B = multifamily, C1 = vacant lot, D1 = ag land, E = rural w/ improvements,
F1/F2 = commercial/industrial, G = minerals, J = utilities, M1 = mobile home).
"""

from __future__ import annotations

from datetime import date, datetime, timedelta

from . import config

DEED_RECORDING_FEE = 40.0

CLASS_LABELS = {
    "A": "Single-family residential",
    "B": "Multifamily residential",
    "C1": "Vacant lot / land",
    "C2": "Colonia lot",
    "D1": "Qualified agricultural land",
    "D2": "Improvements on ag land",
    "E": "Rural land with improvements",
    "F1": "Commercial real property",
    "F2": "Industrial real property",
    "G": "Oil / gas / mineral interest",
    "J": "Utility property",
    "L1": "Commercial personal property",
    "L2": "Industrial personal property",
    "M1": "Mobile / manufactured home",
    "O": "Residential inventory",
    "S": "Special inventory",
    "X": "Exempt property",
}

# Classes where a residence homestead or ag/mineral status is plausible,
# which triggers the 2-year redemption period under §34.21(a).
LONG_REDEMPTION_CLASSES = ("A", "B", "E", "M", "D1", "D2", "G", "C2")
IMPROVED_RESIDENTIAL = ("A", "B", "E", "M")


def _class_group(class_code: str) -> str:
    code = (class_code or "").upper().strip()
    for prefix in ("C1", "C2", "D1", "D2", "F1", "F2", "L1", "L2", "M1"):
        if code.startswith(prefix):
            return prefix
    return code[:1]


def _to_float(value) -> float:
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _parse_date(value) -> date | None:
    if not value:
        return None
    try:
        return datetime.fromisoformat(str(value).replace("Z", "")).date()
    except ValueError:
        return None


def _years_since(d: date | None) -> float:
    if not d:
        return 0.0
    return max(0.0, (date.today() - d).days / 365.25)


# ---------------------------------------------------------------------------
# Redemption analysis  ("likelihood of repayment")
# ---------------------------------------------------------------------------

def redemption_analysis(prop: dict, metrics: dict) -> dict:
    group = _class_group(prop.get("class_code", ""))
    legal = (prop.get("legal_desc_l", "") or "").upper()

    class_long = group in LONG_REDEMPTION_CLASSES or "MINERAL" in legal
    long_period = class_long
    basis = "class code (inferred)"
    contradicts = False
    cad_homestead = cad_ag = None

    # §34.21(g)(4) points "residence homestead" at §11.13, so the CAD exemption
    # record — not the PTAD class code — is the legally controlling fact. A
    # mineral interest is 2 years under §34.21(a) regardless of exemptions.
    dcad = prop.get("dcad") or None
    if dcad:
        cad_homestead = bool(dcad.get("homestead_exemption"))
        cad_ag = bool(dcad.get("ag_exemption"))
        cad_long = cad_homestead or cad_ag or group == "G" or "MINERAL" in legal
        contradicts = cad_long != class_long
        long_period = cad_long
        basis = "CAD exemption record (confirmed)"

    period = "2 years" if long_period else "180 days"

    # Owners (or heirs, or their lenders) redeem when the property is worth
    # meaningfully more than what it takes to redeem, and when someone is
    # still attached to it (an occupied house vs. a forgotten sliver lot).
    points = 0
    reasons = []
    if group in IMPROVED_RESIDENTIAL:
        points += 2
        reasons.append("improved residential — owners fight for houses")
    if metrics["equity_ratio"] >= 3:
        points += 2
        reasons.append(f"large equity cushion ({metrics['equity_ratio']:.1f}x) motivates redemption")
    elif metrics["equity_ratio"] >= 1.5:
        points += 1
        reasons.append("moderate equity motivates redemption")
    if prop.get("sale_type") in ("STRUCK OFF", "FUTURE SALE") and prop.get("struck_off_date"):
        points -= 2
        reasons.append("already struck off once — owner showed no interest")
    if metrics["equity_ratio"] < 1:
        points -= 2
        reasons.append("owes more than it's worth — redemption irrational")

    likelihood = "HIGH" if points >= 3 else "MEDIUM" if points >= 1 else "LOW"

    # Redemption is not a loss: statute pays the buyer a 25% premium on the
    # purchase price if redeemed in year 1 (50% in year 2).
    bid = metrics["minimum_bid"]
    return {
        "period": period,
        "period_long": long_period,
        "likelihood": likelihood,
        "reasons": reasons,
        "redeem_yr1_profit": round(bid * 0.25, 2),
        "redeem_yr2_profit": round(bid * 0.50, 2) if long_period else None,
        "basis": basis,
        "class_period": "2 years" if class_long else "180 days",
        "cad_homestead": cad_homestead,
        "cad_ag": cad_ag,
        "cad_homestead_date": (dcad or {}).get("homestead_eff_date"),
        "contradicts_class": contradicts,
    }


# ---------------------------------------------------------------------------
# Deal metrics
# ---------------------------------------------------------------------------

def deal_metrics(prop: dict) -> dict:
    value = _to_float(prop.get("value"))
    min_bid = _to_float(prop.get("minimum_bid"))
    judgment_date = _parse_date(prop.get("judgment_date"))
    yrs_pj = _years_since(judgment_date)

    # Taxes accruing AFTER the judgment are not in the minimum bid and the
    # buyer takes subject to them — estimate the exposure.
    post_judgment_taxes = round(value * config.POST_JUDGMENT_TAX_RATE * yrs_pj, 2)
    all_in = round(min_bid + DEED_RECORDING_FEE + post_judgment_taxes, 2)
    all_in_with_qt = round(all_in + config.QUIET_TITLE_COST, 2)

    quick_sale = round(value * config.QUICK_SALE_DISCOUNT, 2)
    profit_quick_sale = round(quick_sale - all_in_with_qt, 2)

    group = _class_group(prop.get("class_code", ""))
    est_rent = round(value * config.RENT_RATIO_MONTHLY, 2) if group in IMPROVED_RESIDENTIAL else 0.0
    gross_yield = round((est_rent * 12) / all_in, 4) if est_rent and all_in else None

    out = {
        "assessed_value": value,
        "minimum_bid": min_bid,
        "equity_ratio": round(value / min_bid, 2) if min_bid else 0.0,
        "years_since_judgment": round(yrs_pj, 1),
        "est_post_judgment_taxes": post_judgment_taxes,
        "all_in_cost": all_in,
        "all_in_with_quiet_title": all_in_with_qt,
        "est_quick_sale_value": quick_sale,
        "est_profit_quick_sale": profit_quick_sale,
        "est_monthly_rent": est_rent,
        "gross_rental_yield": gross_yield,
    }

    # --- DCAD overlay: every field optional, all additive ---------------------
    # The adjudged value above is frozen at the judgment date; the CAD figure is
    # the current roll. Both are reported; the adjudged value keeps driving the
    # existing metrics so scores stay comparable across runs.
    dcad = prop.get("dcad") or None
    out["dcad_market_value"] = None
    out["dcad_market_value_year"] = None
    out["dcad_value_ratio"] = None
    out["current_equity_ratio"] = None
    out["land_sqft"] = None
    out["land_acres"] = None
    out["buildable_signal"] = None
    if dcad:
        current = dcad.get("market_value")
        out["dcad_market_value"] = current
        out["dcad_market_value_year"] = dcad.get("market_value_year")
        if current and value:
            out["dcad_value_ratio"] = round(current / value, 2)
        if current and min_bid:
            out["current_equity_ratio"] = round(current / min_bid, 2)
        out["land_sqft"] = dcad.get("land_sqft")
        out["land_acres"] = dcad.get("land_acres")
        out["buildable_signal"] = _buildable_signal(dcad.get("land_sqft"))
    return out


def _buildable_signal(land_sqft: float | None) -> str:
    """Coarse size screen for vacant lots.

    Thresholds are configurable assumptions, not sourced zoning minimums —
    see config.DCAD_BUILDABLE_SQFT. The raw square footage is always reported
    alongside so the number can be checked against the actual district.
    """
    if not land_sqft:
        return "UNKNOWN"
    if land_sqft < config.DCAD_SLIVER_SQFT:
        return "SLIVER"
    if land_sqft < config.DCAD_BUILDABLE_SQFT:
        return "BELOW_THRESHOLD"
    return "MEETS_THRESHOLD"


# ---------------------------------------------------------------------------
# Struck-off / county resale inventory  (Tex. Tax Code §34.05)
# ---------------------------------------------------------------------------

def struck_off_analysis(prop: dict, metrics: dict, redemption: dict) -> dict | None:
    """Clock and pricing analysis for property held by the taxing units.

    Property that drew no bid is struck off to the taxing units, who resell it
    later by private or sealed bid rather than at the monthly auction. Two
    things change materially versus buying at auction:

    1. The §34.21 redemption period runs from the date the TAXING UNIT's deed
       was filed — not from the deed you will get. On older inventory it has
       usually already run out, so you buy without redemption risk.
    2. §34.05(i) lets the taxing units accept less than the judgment amount,
       so the posted figure is an asking price, not a floor.

    ⚠️ The feed gives the struck-off DATE, which is when the property was
    struck off at the auction — the taxing unit's deed is filed some weeks
    later, and that filing is what actually starts the clock. Every deadline
    below is therefore an EARLIEST estimate. Confirm the recorded deed date in
    the county deed records before relying on an "expired" answer.
    """
    if prop.get("sale_type") != "STRUCK OFF" and not prop.get("struck_off_date"):
        return None
    struck = _parse_date(prop.get("struck_off_date"))
    if not struck:
        return None

    today = date.today()
    long_period = redemption["period_long"]

    # §34.21(a)/(e) — 2 years for homestead/ag/mineral, 180 days otherwise.
    redeem_deadline = struck + (timedelta(days=730) if long_period else timedelta(days=180))
    # §33.54(a) — 1 year to attack the sale, 2 if homestead/ag at suit-filing.
    # Note §33.54(a)(2)(B) says "appraised OR ELIGIBLE to be appraised" for ag,
    # a wider test than §34.21 uses, so this can only be a lower bound.
    limits_deadline = struck + (timedelta(days=730) if long_period else timedelta(days=365))

    value = metrics.get("dcad_market_value") or metrics["assessed_value"]
    struck_amt = _to_float(prop.get("struck_off_amt")) or metrics["minimum_bid"]

    return {
        "struck_off_date": struck.isoformat(),
        "years_held": round((today - struck).days / 365.25, 1),
        "asking": struck_amt,
        # §34.05(i) imposes no floor — it only requires the taxing units to
        # consent — so this is a negotiating anchor, not a rule. See config.
        "offer_anchor": round(value * config.STRUCK_OFF_OFFER_RATIO, 2) if value else None,
        "asking_over_value": round(struck_amt / value, 2) if value else None,
        "redemption_deadline": redeem_deadline.isoformat(),
        "redemption_expired": today > redeem_deadline,
        "limitations_deadline": limits_deadline.isoformat(),
        "limitations_expired": today > limits_deadline,
        "dates_are_estimates": True,
        "contact": config.STRUCK_OFF_CONTACT,
    }


# ---------------------------------------------------------------------------
# Risk flags
# ---------------------------------------------------------------------------

def risk_flags(prop: dict, metrics: dict, redemption: dict | None = None) -> list[dict]:
    flags: list[dict] = []
    group = _class_group(prop.get("class_code", ""))
    legal = (prop.get("legal_desc_l", "") or "").upper()
    value = metrics["assessed_value"]
    dcad = prop.get("dcad") or None

    def flag(severity, code, label, detail):
        flags.append({"severity": severity, "code": code, "label": label, "detail": detail})

    if metrics["minimum_bid"] >= value > 0:
        flag("high", "NEGATIVE_EQUITY", "Minimum bid exceeds assessed value",
             f"Bid floor ${metrics['minimum_bid']:,.0f} vs value ${value:,.0f}. Only viable "
             "if the assessment is badly stale or via a struck-off resale offer below judgment.")
    elif metrics["equity_ratio"] < 1.5:
        flag("medium", "THIN_EQUITY", "Thin equity margin",
             "Less than 1.5x value-to-bid. Post-judgment taxes, repairs, or quiet-title costs can erase the spread.")

    if value and value < 10000:
        flag("medium", "TINY_VALUE", "Very low assessed value",
             "Often a sliver, drainage strip, easement remnant, or landlocked tract. Pull the plat before bidding.")

    if group in ("C1", "C2") or group.startswith("D"):
        size = ""
        if metrics.get("land_sqft"):
            acres = metrics.get("land_acres")
            size = (f" DCAD land size {metrics['land_sqft']:,.0f} sq ft"
                    + (f" ({acres:.3f} ac)." if acres else "."))
        flag("medium", "VACANT_LAND", "Vacant / unimproved land",
             "No rental income. Verify legal access, utilities, zoning, floodplain, "
             "and buildability." + size)

    # The class-code homestead guess is only shown when the CAD record has not
    # answered the question — once it has, the confirmed/contradiction flags
    # below carry the information instead.
    if group in IMPROVED_RESIDENTIAL and not dcad:
        flag("medium", "POSSIBLE_HOMESTEAD", "Possible homestead — 2-year redemption",
             "If owner-occupied: 2-year redemption (§34.21), likely occupied at sale "
             "(eviction via writ of possession, §33.51), and title insurance is "
             "effectively unavailable until redemption expires.")

    if group == "M1" or "MOBILE HOME" in legal or "MFG HOME" in legal:
        flag("high", "MOBILE_HOME", "Manufactured home",
             "The home may be titled as personal property through TDHCA and may not convey "
             "with the land — or may be removed before you take possession.")

    if group == "G" or "MINERAL" in legal:
        flag("medium", "MINERAL_INTEREST", "Mineral interest",
             "You are buying a mineral estate, not surface land. 2-year redemption applies. Value depends on production/royalties.")

    if "UNDIVIDED" in legal:
        flag("high", "UNDIVIDED_INTEREST", "Undivided fractional interest",
             "You would co-own with strangers/heirs. Exit usually requires a partition suit.")

    if "CONDOMINIUM" in legal or "CONDO" in legal:
        flag("medium", "CONDO", "Condominium unit",
             "Post-sale HOA assessments start accruing against you immediately; verify the association's health and any super-lien claims.")

    if ("PART OF" in legal or "MORE LESS" in legal) and group not in IMPROVED_RESIDENTIAL:
        flag("medium", "PARTIAL_TRACT", "Partial / metes-and-bounds tract",
             "Legal description carves a piece out of a larger tract. Budget for a survey; confirm access.")

    if not (prop.get("prop_address_one") or "").strip():
        flag("medium", "NO_ADDRESS", "No situs address",
             "Parcel must be located from the legal description / CAD map. Frequently unbuildable remnants.")

    if metrics["years_since_judgment"] > 3:
        flag("medium", "STALE_JUDGMENT", "Old judgment",
             f"Judgment is {metrics['years_since_judgment']:.0f} years old: assessed value is stale and "
             f"~${metrics['est_post_judgment_taxes']:,.0f} of post-judgment taxes (not in the bid) have likely accrued.")

    if prop.get("_detail_error"):
        flag("high", "DATA_INCOMPLETE", "Detail record unavailable",
             "Full judgment data could not be fetched; re-run before relying on this analysis.")

    # --- DCAD-derived flags (all skipped when there is no CAD record) --------
    if dcad:
        red = redemption or {}
        if dcad.get("homestead_exemption"):
            flag("medium" if red.get("class_period") == "2 years" else "high",
                 "CAD_HOMESTEAD", "Homestead exemption on the CAD record — 2-year redemption",
                 f"DCAD account {prop.get('account_nbr','')} carries a homestead exemption"
                 + (f" (effective {dcad['homestead_eff_date']})" if dcad.get("homestead_eff_date") else "")
                 + ". §34.21(g)(4) adopts the §11.13 residence-homestead definition, so this — "
                   "not the class code — controls: 2-year redemption at a 25%/50% premium, and a "
                   "2-year §33.54 limitations period. Note the statute tests status when the tax "
                   "SUIT was filed; this is the current roll, so confirm the exemption history.")
        if dcad.get("ag_exemption"):
            flag("medium", "CAD_AG_EXEMPTION", "Ag / open-space appraisal on the CAD record",
                 "Land in ag or open-space appraisal redeems in 2 years if the ch. 23 application "
                 "was finally approved (§34.21(g)(1)). Ask DCAD whether the account is 1-d "
                 "(Subchapter C — rollback triggers on SALE, §23.46(c)) or 1-d-1 (Subchapter D — "
                 "rollback on change of use, §23.55). A 1-d rollback is 3 years of tax plus "
                 "interest, secured by a fresh lien on the land you just bought.")
        if red.get("contradicts_class"):
            if red.get("period_long"):
                flag("high", "REDEMPTION_LONGER_THAN_CLASS",
                     "CAD contradicts the class code — redemption is LONGER than it looks",
                     f"Class code suggests {red.get('class_period')}, but the CAD exemption record "
                     "puts this at 2 years. Classic contiguous-lot homestead trap: a bare lot inside "
                     "the owner's §11.13 homestead account redeems in 2 years, not 180 days. Your "
                     "capital is locked roughly twice as long as the class code implies.")
            else:
                flag("medium", "REDEMPTION_SHORTER_THAN_CLASS",
                     "CAD contradicts the class code — redemption may be SHORTER than it looks",
                     f"Class code suggests {red.get('class_period')}, but the CAD record shows no "
                     "homestead or ag exemption, which points to 180 days and a 1-year §33.54 bar "
                     "— a materially better deal at the same price (a rental or already-vacant house). "
                     "Caveat: §34.21 tests status when the SUIT was filed and this is the current "
                     "roll, so verify the exemption history before relying on the shorter period.")

        signal = metrics.get("buildable_signal")
        if group in ("C1", "C2") or group.startswith("D"):
            if signal == "SLIVER":
                flag("high", "LOT_SLIVER", "Lot is very small — likely unbuildable remnant",
                     f"DCAD land size {metrics['land_sqft']:,.0f} sq ft is under the "
                     f"{config.DCAD_SLIVER_SQFT:,.0f} sq ft sliver threshold. Typically a drainage "
                     "strip, alley sliver, or landlocked remnant. §34.0101 lets the county sell such "
                     "parcels privately to an abutting owner — that is often the only exit.")
            elif signal == "BELOW_THRESHOLD":
                flag("medium", "LOT_BELOW_BUILDABLE", "Lot below the buildable-size assumption",
                     f"DCAD land size {metrics['land_sqft']:,.0f} sq ft is under the configured "
                     f"{config.DCAD_BUILDABLE_SQFT:,.0f} sq ft assumption"
                     + (f"; DCAD zoning label: {dcad['land_zoning']}." if dcad.get("land_zoning") else ".")
                     + " That threshold is an assumption, not a sourced minimum — confirm the actual "
                       "district minimum lot area and replat requirements with the city.")
            elif signal == "UNKNOWN":
                flag("info", "LOT_SIZE_UNKNOWN", "CAD land size unavailable",
                     "DCAD reports no usable land area for this account (missing, zero, or an "
                     "unspecified unit of measure). Buildability cannot be screened — measure it "
                     "on the DCAD map or the plat.")

        ratio = metrics.get("dcad_value_ratio")
        if ratio and ratio >= config.DCAD_VALUE_DIVERGENCE:
            flag("info", "VALUE_UP_VS_JUDGMENT", "Current CAD value far above the adjudged value",
                 f"DCAD {metrics['dcad_market_value']:,.0f} vs adjudged {value:,.0f} ({ratio:.1f}x). "
                 "The adjudged value is frozen at the judgment date and understates the equity here; "
                 "expect more competition, and more post-judgment tax than the frozen value implies.")
        elif ratio and ratio <= (1 / config.DCAD_VALUE_DIVERGENCE):
            flag("high", "VALUE_DOWN_VS_JUDGMENT", "Current CAD value far BELOW the adjudged value",
                 f"DCAD {metrics['dcad_market_value']:,.0f} vs adjudged {value:,.0f} ({ratio:.2f}x). "
                 "The equity ratio driving this score is computed on the stale adjudged value and is "
                 "overstated. The property may have been demolished, damaged, or reappraised down.")

        if dcad.get("total_exemption"):
            flag("medium", "CAD_TOTAL_EXEMPTION", "Account is totally exempt on the CAD roll",
                 "Usually government, church, or charity ownership — often already acquired by a "
                 "taxing unit. Confirm who actually owns this before spending diligence time on it.")

        if group in ("C1", "C2") and dcad.get("year_built"):
            flag("medium", "CAD_IMPROVEMENT_ON_VACANT", "CAD shows a structure on a 'vacant' lot",
                 f"Class code says vacant land, but DCAD records a structure built "
                 f"{dcad['year_built']}"
                 + (f" with {dcad['living_area_sqft']:,} sq ft of living area" if dcad.get("living_area_sqft") else "")
                 + ". Expect an occupant, condition risk, and a possible homestead claim.")

    # Constants of the asset class — shown so nobody forgets them.
    flag("info", "NO_WARRANTY_DEED", "Deed without warranty",
         "You receive a sheriff's/constable's deed with no title warranty and no title insurance. "
         "Plan on a quiet-title action (or waiting out redemption + limitations) before resale to a financed buyer.")
    flag("info", "IRS_LIEN_CHECK", "Check for federal tax liens",
         "IRS liens survive unless the IRS was noticed 25+ days pre-sale, and the U.S. has a 120-day redemption right. "
         "Search the county deed records for 'Notice of Federal Tax Lien' against the owner.")
    flag("info", "SURVIVING_LIENS", "Liens not joined in the suit survive",
         "The judgment only wipes liens of parties named in the lawsuit. Check for municipal/code-enforcement, "
         "demolition, mowing, and utility liens — cities often don't join them.")

    return flags


# ---------------------------------------------------------------------------
# Deal score
# ---------------------------------------------------------------------------

def deal_score(prop: dict, metrics: dict, flags: list[dict]) -> int:
    score = 50.0
    # Equity is the engine of the deal: up to +35.
    score += min(metrics["equity_ratio"], 5.0) * 7
    for f in flags:
        if f["severity"] == "high":
            score -= 15
        elif f["severity"] == "medium":
            score -= 6
    group = _class_group(prop.get("class_code", ""))
    if group in IMPROVED_RESIDENTIAL and (prop.get("prop_address_one") or "").strip():
        score += 5
    if prop.get("sale_type") in ("STRUCK OFF",):
        score += 3  # resale offers below judgment are negotiable
    return int(max(0, min(100, round(score))))


# ---------------------------------------------------------------------------
# Due-diligence checklist (mirrors CHECKLIST.md)
# ---------------------------------------------------------------------------

def build_checklist(prop: dict, metrics: dict, flags: list[dict], redemption: dict) -> list[dict]:
    """Checklist items: status 'auto' (computed here) or 'manual' (human task).
    Manual items carry a link when a public lookup exists."""
    acct = prop.get("account_nbr", "")
    cause = prop.get("cause_nbr", "")
    lat_lon = None
    geom = prop.get("geometry") or {}
    if geom.get("coordinates"):
        lon, lat = geom["coordinates"][0], geom["coordinates"][1]
        lat_lon = f"{lat},{lon}"
    flag_codes = {f["code"] for f in flags}

    items = [
        # --- Valuation ---
        {"section": "Valuation", "status": "auto",
         "text": f"Assessed/adjudged value ${metrics['assessed_value']:,.0f} vs minimum bid "
                 f"${metrics['minimum_bid']:,.0f} — equity ratio {metrics['equity_ratio']:.2f}x"},
    ]

    dcad = prop.get("dcad") or None
    if dcad:
        bits = []
        if metrics.get("dcad_market_value"):
            year = metrics.get("dcad_market_value_year") or "current roll"
            bits.append(f"market value ${metrics['dcad_market_value']:,.0f} ({year})")
        if metrics.get("land_sqft"):
            acres = metrics.get("land_acres")
            bits.append(f"land {metrics['land_sqft']:,.0f} sq ft"
                        + (f" ({acres:.3f} ac)" if acres else ""))
        elif dcad.get("land_area_raw"):
            bits.append(f"land {dcad['land_area_raw']:,.0f} {dcad.get('land_area_uom') or 'units'} (unit unconfirmed)")
        if dcad.get("year_built"):
            bits.append(f"built {dcad['year_built']}")
        if dcad.get("living_area_sqft"):
            bits.append(f"{dcad['living_area_sqft']:,} sq ft living area")
        exempt = ", ".join(dcad.get("exemptions") or []) or "none"
        bits.append(f"exemptions: {exempt}")
        if dcad.get("owner_name"):
            bits.append(f"owner of record: {dcad['owner_name']}")
        items.append(
            {"section": "Valuation", "status": "auto",
             "text": "DCAD bulk roll — " + "; ".join(bits),
             "link": "https://www.dallascad.org/SearchAcct.aspx"})
        items.append(
            {"section": "Legal & Title", "status": "manual",
             "text": f"Deed-records search on the CAD owner of record "
                     f"\"{dcad.get('owner_name') or 'unknown'}\" for federal tax liens, abstracts of "
                     "judgment, and municipal/code liens",
             "link": "https://dallas.tx.publicsearch.us/"})
    else:
        items.append(
            {"section": "Valuation", "status": "manual",
             "text": f"Pull current DCAD record for account {acct}: verify market value, exemptions "
                     "(homestead/ag flips redemption to 2 years), improvement details, and owner of record",
             "link": "https://www.dallascad.org/SearchAcct.aspx"})

    items += [
        {"section": "Valuation", "status": "manual",
         "text": "Run comps (NTREIS/MLS or RentCast) — assessed value is not market value; "
                 "confirm ARV and quick-sale value independently"},
        # --- Physical ---
        {"section": "Physical", "status": "manual",
         "text": "Street-view + drive-by: occupancy, condition, roof, boarded windows, demolition notices",
         "link": f"https://www.google.com/maps?q&layer=c&cbll={lat_lon}" if lat_lon else None},
        {"section": "Physical", "status": "manual",
         "text": "Check FEMA flood zone and city zoning; for vacant land confirm legal access and utilities",
         "link": "https://msc.fema.gov/portal/search" + (f"?AddressQuery={prop.get('address_full','')}" if prop.get("address_full") else "")},
        # --- Legal / title ---
        {"section": "Legal & Title", "status": "auto",
         "text": f"Cause {cause} — {prop.get('case_style', 'style unknown')}; "
                 f"judgment {prop.get('judgment_date') or 'date unknown'}"},
        {"section": "Legal & Title", "status": "manual",
         "text": "Read the judgment: confirm every lienholder and heir was named and served "
                 "(unnamed parties' interests survive the sale)",
         "link": "https://courtsportal.dallascounty.org/DALLASPROD"},
        {"section": "Legal & Title", "status": "manual",
         "text": "Deed-records search on the owner: federal tax liens, abstracts of judgment, "
                 "child-support liens, municipal/code liens, HOA liens, easements",
         "link": "https://dallas.tx.publicsearch.us/"},
        {"section": "Legal & Title", "status": "manual",
         "text": "Check for bankruptcy filings by the owner (automatic stay can void the sale) — PACER search"},
        {"section": "Legal & Title", "status": "auto" if "IRS_LIEN_CHECK" in flag_codes else "manual",
         "text": "IRS lien exposure: 120-day federal redemption right if a noticed federal lien exists"},
        # --- Redemption / waiting period ---
        {"section": "Redemption", "status": "auto",
         "text": f"Estimated redemption period: {redemption['period']} "
                 f"(likelihood of redemption: {redemption['likelihood']}); "
                 f"if redeemed in year 1 you receive a 25% premium ≈ ${redemption['redeem_yr1_profit']:,.0f}"},
        {"section": "Redemption",
         "status": "auto" if redemption.get("cad_homestead") is not None else "manual",
         "text": (f"CAD exemption record checked: homestead="
                  f"{'YES' if redemption.get('cad_homestead') else 'no'}, "
                  f"ag={'YES' if redemption.get('cad_ag') else 'no'} → {redemption['period']}"
                  + (f" (class code alone suggested {redemption['class_period']} — CONFLICT, "
                     "verify exemption status as of the suit-filing date)"
                     if redemption.get("contradicts_class") else "")
                  ) if redemption.get("cad_homestead") is not None else
                 ("Confirm homestead/ag exemption status on CAD as of judgment date — this, not the class code, "
                  "legally controls whether redemption is 2 years or 180 days")},
        # --- Money ---
        {"section": "Economics", "status": "auto",
         "text": f"All-in estimate ${metrics['all_in_cost']:,.0f} "
                 f"(+ quiet title ≈ ${metrics['all_in_with_quiet_title']:,.0f}); "
                 f"est. post-judgment taxes ${metrics['est_post_judgment_taxes']:,.0f} NOT included in bid"},
        {"section": "Economics", "status": "manual",
         "text": "Get exact payoff of post-judgment taxes from the Dallas County Tax Office before sale day",
         "link": "https://www.dallasact.com/"},
        # --- Process ---
        {"section": "Process", "status": "manual",
         "text": "Obtain §34.015 written statement (bidder certificate) from the county tax office — "
                 "required to receive a deed; takes days, do it before auction week"},
        {"section": "Process", "status": "manual",
         "text": "Register (and complete training) on the Dallas online auction site; fund your deposit",
         "link": "https://dallas.texas.sheriffsaleauctions.com"},
    ]
    if prop.get("sale_type") == "STRUCK OFF":
        items.append({"section": "Process", "status": "manual",
                      "text": "Struck-off property: submit a sealed resale offer under §34.05(i) "
                              "(can be below the judgment amount) — "
                              "Dallas County Public Works Property Division, (214) 653-6400. "
                              "Ask the taxing entities and the city for surviving liens first: "
                              "the county's resale FAQ makes that the buyer's sole obligation"})
    # Stable sort keeps each section contiguous for the report's grouped list,
    # regardless of the order optional items were appended in.
    order = {"Valuation": 0, "Physical": 1, "Legal & Title": 2,
             "Redemption": 3, "Economics": 4, "Process": 5}
    items.sort(key=lambda it: order.get(it["section"], 99))
    for item in items:
        item.setdefault("link", None)
    return items


# ---------------------------------------------------------------------------
# Top-level per-property analysis
# ---------------------------------------------------------------------------

def analyze(prop: dict) -> dict:
    metrics = deal_metrics(prop)
    redemption = redemption_analysis(prop, metrics)
    flags = risk_flags(prop, metrics, redemption)
    score = deal_score(prop, metrics, flags)
    group = _class_group(prop.get("class_code", ""))
    return {
        **prop,
        "metrics": metrics,
        "redemption": redemption,
        "struck_off": struck_off_analysis(prop, metrics, redemption),
        "flags": flags,
        "score": score,
        "class_group": group,
        "class_label": CLASS_LABELS.get(group, prop.get("class_code") or "Unknown"),
        "checklist": build_checklist(prop, metrics, flags, redemption),
    }
