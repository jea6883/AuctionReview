"""Configuration. Everything can be overridden by environment variables or CLI flags.

Secrets (RentCast key, etc.) are read from a local .env file if present —
never commit .env; .gitignore already excludes it.
"""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
CACHE_DIR = DATA_DIR / "cache"
DCAD_DIR = DATA_DIR / "dcad"            # bulk appraisal-roll archives
DCAD_CACHE_DIR = DATA_DIR / "dcad_cache"  # per-account extracted records


def _load_dotenv() -> None:
    """Tiny .env loader so we stay dependency-free."""
    env_file = PROJECT_ROOT / ".env"
    if not env_file.exists():
        return
    for line in env_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip())


_load_dotenv()

# --- Target market -----------------------------------------------------------
COUNTY = os.environ.get("AR_COUNTY", "DALLAS COUNTY")
STATE = os.environ.get("AR_STATE", "TX")
SALE_TYPES = os.environ.get("AR_SALE_TYPES", "SALE,RESALE,STRUCK OFF,FUTURE SALE")

# --- LGBS API ----------------------------------------------------------------
LGBS_BASE = "https://taxsales.lgbs.com/api/property_sales/"
PAGE_SIZE = 200
DETAIL_DELAY_SECONDS = 0.15      # politeness delay between detail requests
CACHE_TTL_DAYS = 3               # detail records refetched after this age
USER_AGENT = "AuctionReview/0.1 (personal due-diligence research tool)"

# --- Optional enrichment -----------------------------------------------------
# https://www.rentcast.io/api — free tier: 50 requests/month
RENTCAST_API_KEY = os.environ.get("RENTCAST_API_KEY", "")

# --- Dallas CAD (DCAD) bulk appraisal roll -----------------------------------
# DCAD has no API and its robots.txt disallows /Acct* record pages, so we use
# the published bulk data products instead: one ~200 MB download per month.
DCAD_ENABLED = os.environ.get("AR_DCAD_ENABLED", "1").strip().lower() not in ("0", "false", "no")
DCAD_DATA_PRODUCTS_URL = "https://www.dallascad.org/DataProducts.aspx"
# Datasets to merge, in precedence order. 'certified' carries market values
# (the in-progress roll has none); 'current' has fresher ownership and covers
# accounts the certified roll misses. First dataset to supply a field wins.
DCAD_DATASETS = [s for s in os.environ.get("AR_DCAD_DATASETS", "certified,current").split(",") if s.strip()]
DCAD_TTL_DAYS = float(os.environ.get("AR_DCAD_TTL_DAYS", "30"))   # roll updates monthly
DCAD_DELAY_SECONDS = float(os.environ.get("AR_DCAD_DELAY", "1.0"))  # politeness delay

# Buildability screen for vacant lots. ASSUMPTION, NOT A SOURCED LEGAL MINIMUM:
# there is no single county-wide minimum lot size — every Dallas-area city sets
# its own by zoning district, and the DCAD zoning label (surfaced as
# `land_zoning`) is not reliably parseable into one. 5,000 sq ft is used as a
# generic "plausibly buildable somewhere" floor; for reference, the most common
# single-family district in the DCAD roll is "SINGLE FAMILY 7500 SQFT"
# (~134k parcels), while many inner-city districts permit smaller lots.
# Always confirm the actual district minimum with the city before bidding.
DCAD_BUILDABLE_SQFT = float(os.environ.get("AR_DCAD_BUILDABLE_SQFT", "5000"))
# Below this, a parcel reads as a sliver / drainage strip / alley remnant.
DCAD_SLIVER_SQFT = float(os.environ.get("AR_DCAD_SLIVER_SQFT", "2000"))
# Flag when the current CAD market value diverges from the frozen adjudged
# value by at least this ratio in either direction.
DCAD_VALUE_DIVERGENCE = float(os.environ.get("AR_DCAD_VALUE_DIVERGENCE", "1.5"))

# --- Struck-off / county resale inventory (Tex. Tax Code §34.05) --------------
# Property that drew no bid at auction is struck off to the taxing units and
# resold later by private or sealed bid, negotiated rather than auctioned.
STRUCK_OFF_CONTACT = ("Dallas County Public Works, Property Division — 214-653-6400 "
                      "(county resale FAQ; 214-653-7151 also listed elsewhere)")
# Opening-offer anchor, as a fraction of current CAD market value. ASSUMPTION,
# NOT A RULE: §34.05(i) sets no floor on a resale price, it only requires the
# taxing units to consent. Tune this from what offers actually get accepted.
STRUCK_OFF_OFFER_RATIO = float(os.environ.get("AR_STRUCK_OFF_OFFER_RATIO", "0.40"))

# --- Underwriting assumptions (tune to your strategy) -------------------------
# Discount applied to assessed/adjudged value to estimate quick-sale price of a
# tax-deed property before quiet title / title insurance is available.
QUICK_SALE_DISCOUNT = float(os.environ.get("AR_QUICK_SALE_DISCOUNT", "0.65"))
# Rough monthly rent as a fraction of market value for improved residential
# property (used only when no RentCast estimate is available).
RENT_RATIO_MONTHLY = float(os.environ.get("AR_RENT_RATIO", "0.008"))
# Budget for a quiet-title suit (attorney + filing + service by publication).
QUIET_TITLE_COST = float(os.environ.get("AR_QUIET_TITLE_COST", "4500"))
# Estimated annual property-tax accrual after the judgment date, as a fraction
# of assessed value (post-judgment taxes are NOT in the minimum bid — Tex. Tax
# Code §34.01 sale extinguishes only the taxes included in the judgment).
POST_JUDGMENT_TAX_RATE = float(os.environ.get("AR_PJ_TAX_RATE", "0.022"))
