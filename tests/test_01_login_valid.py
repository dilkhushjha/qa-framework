# tests/test_01_login_valid.py
# Journey: Standard user logs in successfully and lands on the inventory page.

from config.settings import VALID_USER, VALID_PASS
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_valid_login_lands_on_inventory(driver):
    """
    GIVEN a valid username and password
    WHEN  the user submits the login form
    THEN  they should land on the inventory page
    """
    LoginPage(driver).open().login(VALID_USER, VALID_PASS)
    inventory = InventoryPage(driver)

    assert inventory.is_loaded(), \
        f"Expected inventory page, got URL: {driver.current_url}"


def test_valid_login_shows_products(driver):
    """
    GIVEN a successful login
    WHEN  the inventory page loads
    THEN  at least one product should be displayed
    """
    LoginPage(driver).open().login(VALID_USER, VALID_PASS)
    inventory = InventoryPage(driver)

    count = inventory.get_product_count()
    assert count > 0, f"Expected products on inventory page, found {count}"
