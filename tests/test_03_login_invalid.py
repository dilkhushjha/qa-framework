# tests/test_03_login_invalid.py
# Journey: Wrong credentials show an error. Empty fields also show errors.

from config.settings import VALID_USER, INVALID_PASS
from pages.login_page import LoginPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_wrong_password_shows_error(driver):
    """
    GIVEN a valid username but wrong password
    WHEN  the user submits the login form
    THEN  an error message should appear
    """
    page = LoginPage(driver).open().login(VALID_USER, INVALID_PASS)

    assert page.is_error_displayed(), \
        "Expected an error for wrong credentials"


def test_wrong_password_error_content(driver):
    """
    GIVEN wrong credentials
    WHEN  the user submits
    THEN  the error should mention username/password mismatch
    """
    page = LoginPage(driver).open().login(VALID_USER, INVALID_PASS)
    error = page.get_error_message().lower()

    assert "username and password do not match" in error or "epic sadface" in error, \
        f"Unexpected error text: '{error}'"


def test_empty_credentials_shows_error(driver):
    """
    GIVEN empty username and password fields
    WHEN  the user clicks login
    THEN  an error should prompt them to enter a username
    """
    page = LoginPage(driver).open().click_login()

    assert page.is_error_displayed(), \
        "Expected an error when submitting empty credentials"

    error = page.get_error_message().lower()
    assert "username is required" in error, \
        f"Expected 'username is required', got: '{error}'"
