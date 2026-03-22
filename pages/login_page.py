# pages/login_page.py
from config.settings import BASE_URL, TIMEOUT
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class LoginPage:
    # ── Selectors ─────────────────────────────────────────────────────────────
    INPUT_USERNAME = (By.ID,            "user-name")
    INPUT_PASSWORD = (By.ID,            "password")
    BTN_LOGIN = (By.ID,            "login-button")
    LBL_ERROR = (By.CSS_SELECTOR,  "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def open(self):
        """Navigate to the login page and wait for it to be ready."""
        self.driver.get(BASE_URL)
        self.wait.until(EC.presence_of_element_located(self.BTN_LOGIN))
        return self

    def enter_username(self, value: str):
        el = self.wait.until(
            EC.presence_of_element_located(self.INPUT_USERNAME))
        el.clear()
        el.send_keys(value)
        return self

    def enter_password(self, value: str):
        el = self.driver.find_element(*self.INPUT_PASSWORD)
        el.clear()
        el.send_keys(value)
        return self

    def click_login(self):
        self.driver.find_element(*self.BTN_LOGIN).click()
        return self

    def login(self, username: str, password: str):
        """Convenience: fill + submit in one call."""
        return self.enter_username(username).enter_password(password).click_login()

    def get_error_message(self) -> str:
        return self.wait.until(EC.presence_of_element_located(self.LBL_ERROR)).text

    def is_error_displayed(self) -> bool:
        try:
            return self.driver.find_element(*self.LBL_ERROR).is_displayed()
        except Exception:
            return False
