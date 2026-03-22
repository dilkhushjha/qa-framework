# tests/test_10_logout.py
# Journey: Logged-in user logs out and is returned to the login page.

from config.settings import VALID_USER, VALID_PASS
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_logout_redirects_to_login(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  they open the menu and click logout
    THEN  they should be redirected to the login page
    """
    InventoryPage(logged_in_driver).logout()

    assert "saucedemo.com" in logged_in_driver.current_url
    assert "inventory" not in logged_in_driver.current_url, \
        "User should not still be on inventory after logout"


def test_logout_shows_login_form(logged_in_driver):
    """
    GIVEN a user who has just logged out
    WHEN  the login page loads
    THEN  the username/password fields and login button should be visible
    """
    InventoryPage(logged_in_driver).logout()

    page = LoginPage(logged_in_driver)
    assert page.is_error_displayed() is False, \
        "No error should show on a fresh login page after logout"

    # Verify login form elements are present
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    wait = WebDriverWait(logged_in_driver, 5)
    wait.until(EC.presence_of_element_located(page.BTN_LOGIN))


def test_logged_out_user_cannot_access_inventory(logged_in_driver):
    """
    GIVEN a user who has logged out
    WHEN  they try to navigate directly to /inventory
    THEN  they should be redirected back to login (not shown the inventory)
    """
    InventoryPage(logged_in_driver).logout()
    logged_in_driver.get("https://www.saucedemo.com/inventory.html")

    assert "inventory" not in logged_in_driver.current_url, \
        "Logged-out user should not be able to access inventory directly"
