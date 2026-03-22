# config/settings.py
# Central config for QA regression suite.

BASE_URL = "https://www.saucedemo.com"
TIMEOUT = 10      # seconds for element waits
HEADLESS = True    # Chrome runs silently — no browser window popping up

# ── Credentials ───────────────────────────────────────────────────────────────
VALID_USER = "standard_user"
VALID_PASS = "secret_sauce"
LOCKED_USER = "locked_out_user"
INVALID_PASS = "wrong_password_123"

# ── Products ──────────────────────────────────────────────────────────────────
PRODUCT_BACKPACK = "Sauce Labs Backpack"
PRODUCT_BIKE_LIGHT = "Sauce Labs Bike Light"
PRODUCT_ONESIE = "Sauce Labs Onesie"

# ── Checkout ──────────────────────────────────────────────────────────────────
CHECKOUT_FIRST = "Jane"
CHECKOUT_LAST = "Smith"
CHECKOUT_ZIP = "90210"
