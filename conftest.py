"""
conftest.py — pytest fixtures + HealBot integration

HOW TO RUN:
  PowerShell:
    $env:HEALBOT_API_KEY = "hb_live_..."
    pytest

  CMD:
    set HEALBOT_API_KEY=hb_live_...
    pytest

Chrome runs headlessly (no windows pop up). Set HEADLESS=False in
config/settings.py if you want to see the browser.
"""
from config.settings import VALID_USER, VALID_PASS
from pages.login_page import LoginPage
from utils.driver import get_driver
import pytest
import sys
import os

# ── MUST BE FIRST: sys.path before any local imports ─────────────────────────
_QA_DIR = os.path.dirname(os.path.abspath(__file__))
if _QA_DIR not in sys.path:
    sys.path.insert(0, _QA_DIR)

# ── Add HealBot SDK to sys.path ───────────────────────────────────────────────
# Folder layout on disk:
#   SaaS/
#     v7/
#       backend/
#         sdk/        ← healbot package lives here
#     qa-framework/   ← this file lives here
#
_SDK_PATH = os.path.normpath(os.path.join(
    _QA_DIR, "..", "v7", "backend", "sdk"))

# Override with env var if your folder names differ
_env_sdk = os.environ.get("HEALBOT_SDK_PATH", "").strip()
if _env_sdk:
    _SDK_PATH = os.path.normpath(_env_sdk)

if os.path.isdir(os.path.join(_SDK_PATH, "healbot")):
    if _SDK_PATH not in sys.path:
        sys.path.insert(0, _SDK_PATH)

# ── Local imports (safe now that sys.path is set) ─────────────────────────────

# ── HealBot session setup ─────────────────────────────────────────────────────
_HEALBOT_KEY = os.environ.get("HEALBOT_API_KEY", "").strip()
_HEALBOT_URL = os.environ.get("HEALBOT_URL", "http://localhost:8000").strip()

_hb = None   # HealBot client — module-scoped so all hooks can see it
_adapter = None   # SeleniumAdapter — kept here for cleanup in sessionfinish

if _HEALBOT_KEY:
    try:
        from healbot.client import HealBot
        from healbot.adapters.selenium_adapter import SeleniumAdapter

        _hb = HealBot(api_key=_HEALBOT_KEY, url=_HEALBOT_URL, verbose=True)

        if not _hb.ping():
            print(f"\n[HealBot] ❌ Cannot reach {_HEALBOT_URL}")
            print(f"[HealBot]    Is 'python run.py' running in v7/ ?")
            _hb = None
        else:
            # Patch WebDriver at CLASS level → every Chrome instance auto-heals
            _adapter = SeleniumAdapter(_hb)
            _adapter.patch()

            # Creates batch + run_id on HealBot → appears in Batches tab immediately
            _hb.start_session(
                name=f"pytest — {os.path.basename(_QA_DIR)}",
                framework="selenium",
            )
            print(f"\n[HealBot] ✅ Healing ACTIVE")
            print(f"[HealBot] 🖥  http://localhost:3000 → Batches tab (live)")

    except ImportError as e:
        print(f"\n[HealBot] ❌ SDK import failed: {e}")
        print(f"[HealBot]    SDK path: {_SDK_PATH}")
        _hb = None
    except Exception as e:
        print(f"\n[HealBot] ❌ {type(e).__name__}: {e}")
        _hb = None
else:
    print("\n[HealBot] Healing DISABLED — set HEALBOT_API_KEY to enable")


# ── Hook: tag each test so HealBot knows which test triggered a heal ──────────
def pytest_runtest_setup(item):
    if _hb:
        _hb._current_test = item.nodeid


# ── Hook: end session and print summary when all tests are done ───────────────
def pytest_sessionfinish(session, exitstatus):
    if not _hb:
        return
    try:
        report = _hb.session_report()
        _hb.end_session()
        if _adapter:
            _adapter.unpatch()

        print("\n" + "─" * 56)
        print("  HealBot Session Summary")
        print("─" * 56)
        print(f"  Healed    : {report['total_heals']}")
        print(f"  Failed    : {report['total_failures']}")
        print(f"  Heal rate : {report['heal_rate']}%")
        if report["heals"]:
            print("\n  What was healed:")
            for h in report["heals"]:
                strat = h.get('strategy', '?')
                before = h.get('original', '')[:40]
                after = h.get('healed', '')[:40]
                print(f"    [{strat:12}] {before} → {after}")
        print(f"\n  Dashboard → http://localhost:3000 (Batches tab)")
        print("─" * 56)
    except Exception as e:
        print(f"\n[HealBot] Session end error: {e}")


# ── Fixtures ──────────────────────────────────────────────────────────────────
# scope="function" → fresh Chrome per test (correct for test isolation)
# Chrome runs headlessly (no window) — controlled by HEADLESS in settings.py

@pytest.fixture(scope="function")
def driver():
    """Fresh headless Chrome for every test. Closes automatically after."""
    d = get_driver()
    yield d
    d.quit()


@pytest.fixture(scope="function")
def logged_in_driver(driver):
    """Chrome already logged in as standard_user."""
    LoginPage(driver).open().login(VALID_USER, VALID_PASS)
    yield driver
