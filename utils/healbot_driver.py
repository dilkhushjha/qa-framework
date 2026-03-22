# utils/healbot_driver.py
#
# HealBotDriver — a transparent wrapper around Selenium's Chrome WebDriver.
#
# Drop-in replacement for get_driver(). Every test continues to work exactly
# as before. The only difference: when find_element raises NoSuchElementException,
# HealBotDriver automatically:
#   1. Converts the broken locator to XPath
#   2. POSTs it to HealBot's /heal endpoint with the current page HTML
#   3. Retries the action with the healed selector
#   4. If healing fails, raises the original exception (test fails normally)
#
# The QA team never sees any of this — their test files are unchanged.

from config.settings import HEADLESS
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium import webdriver
import sys
import os
import json
import urllib.request
import urllib.error

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


# ── HealBot connection settings ───────────────────────────────────────────────
HEALBOT_URL = os.environ.get("HEALBOT_URL",     "http://localhost:8000")
HEALBOT_API_KEY = os.environ.get(
    "HEALBOT_API_KEY", "")   # set before running tests


def _locator_to_xpath(by: str, value: str) -> str:
    """Convert any Selenium locator strategy into an XPath string for HealBot."""
    mapping = {
        By.ID:           f"//*[@id='{value}']",
        By.NAME:         f"//*[@name='{value}']",
        By.CLASS_NAME:   f"//*[contains(@class,'{value}')]",
        By.TAG_NAME:     f"//{value}",
        By.LINK_TEXT:    f"//a[normalize-space()='{value}']",
        By.PARTIAL_LINK_TEXT: f"//a[contains(text(),'{value}')]",
        By.CSS_SELECTOR: value,   # pass through — DOM healer can handle CSS too
        By.XPATH:        value,   # already XPath
    }
    return mapping.get(by, value)


def _call_healbot(selector: str, html: str, test_name: str = "") -> str | None:
    """
    POST to /heal and return the healed selector, or None if healing failed
    or HealBot is unreachable.
    """
    if not HEALBOT_API_KEY:
        print("[HealBot] ⚠ HEALBOT_API_KEY not set — healing skipped")
        return None

    payload = json.dumps({
        "selector":  selector,
        "html":      html,
        "intent":    "",       # auto-inferred from selector by HealBot
        "test_name": test_name,
    }).encode()

    req = urllib.request.Request(
        f"{HEALBOT_URL}/heal",
        data=payload,
        headers={
            "Content-Type":  "application/json",
            "Authorization": f"Bearer {HEALBOT_API_KEY}",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = json.loads(resp.read())
            if data.get("success"):
                print(f"[HealBot] ✅ Healed via {data['strategy']} "
                      f"(score={data['dom_score']}) → {data['healed']}")
                return data["healed"]
            else:
                print(f"[HealBot] ❌ Could not heal: {selector}")
                return None
    except urllib.error.URLError as e:
        print(
            f"[HealBot] ⚠ Unreachable ({e.reason}) — test will fail normally")
        return None
    except Exception as e:
        print(f"[HealBot] ⚠ Unexpected error: {e}")
        return None


class HealBotDriver:
    """
    Wraps webdriver.Chrome. Intercepts find_element and find_elements
    to trigger HealBot when a selector fails.

    All other driver methods (get, current_url, page_source, quit, etc.)
    are passed through transparently via __getattr__.
    """

    def __init__(self, driver: webdriver.Chrome, test_name: str = ""):
        self._driver = driver
        self._test_name = test_name

    # ── Core interception ─────────────────────────────────────────────────────

    def find_element(self, by: str, value: str) -> WebElement:
        try:
            return self._driver.find_element(by, value)
        except NoSuchElementException as original_error:
            print(
                f"\n[HealBot] 🔧 Selector failed: ({by}, '{value}') — attempting heal…")

            healed = _call_healbot(
                selector=_locator_to_xpath(by, value),
                html=self._driver.page_source,
                test_name=self._test_name,
            )

            if healed:
                try:
                    return self._driver.find_element(By.XPATH, healed)
                except NoSuchElementException:
                    print(f"[HealBot] ❌ Healed selector also failed: {healed}")

            raise original_error   # let the test fail normally

    def find_elements(self, by: str, value: str) -> list:
        elements = self._driver.find_elements(by, value)
        if not elements:
            print(
                f"\n[HealBot] 🔧 find_elements returned empty: ({by}, '{value}') — attempting heal…")

            healed = _call_healbot(
                selector=_locator_to_xpath(by, value),
                html=self._driver.page_source,
                test_name=self._test_name,
            )

            if healed:
                healed_results = self._driver.find_elements(By.XPATH, healed)
                if healed_results:
                    return healed_results

        # return original (empty or not) if healing didn't help
        return elements

    # ── WebDriverWait compatibility ───────────────────────────────────────────
    # WebDriverWait uses driver.find_element internally — but it calls it on
    # the real driver, not this wrapper. We expose the real driver for that.

    @property
    def _web_driver(self):
        return self._driver

    # ── Transparent passthrough for everything else ───────────────────────────

    def __getattr__(self, name):
        return getattr(self._driver, name)

    def __repr__(self):
        return f"HealBotDriver(url={self._driver.current_url!r})"


# ── Factory ───────────────────────────────────────────────────────────────────

def get_healbot_driver(test_name: str = "") -> HealBotDriver:
    """
    Drop-in replacement for utils/driver.py::get_driver().
    Returns a HealBotDriver wrapping a real Chrome instance.
    """
    opts = Options()
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--disable-gpu")
    opts.add_argument("--log-level=3")
    if HEADLESS:
        opts.add_argument("--headless=new")

    driver = webdriver.Chrome(options=opts)
    driver.maximize_window()
    return HealBotDriver(driver, test_name=test_name)
