"""Configuration. Everything can be overridden by environment variables or CLI flags.

Secrets (RentCast key, etc.) are read from a local .env file if present —
never commit .env; .gitignore already excludes it.
"""

import os
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
CACHE_DIR = DATA_DIR / "cache"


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
