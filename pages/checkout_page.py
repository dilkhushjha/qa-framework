# pages/checkout_page.py
from config.settings import TIMEOUT
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class CheckoutPage:
    INPUT_FIRST = (By.ID,         "first-name")
    INPUT_LAST = (By.ID,         "last-name")
    INPUT_ZIP = (By.ID,         "postal-code")
    BTN_CONTINUE = (By.ID,         "continue")
    BTN_FINISH = (By.ID,         "finish")
    LBL_COMPLETE = (By.CLASS_NAME, "complete-header")
    SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")
    LBL_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def fill_info(self, first: str, last: str, zip_code: str):
        self.wait.until(EC.presence_of_element_located(
            self.INPUT_FIRST)).clear()
        self.driver.find_element(*self.INPUT_FIRST).send_keys(first)
        self.driver.find_element(*self.INPUT_LAST).clear()
        self.driver.find_element(*self.INPUT_LAST).send_keys(last)
        self.driver.find_element(*self.INPUT_ZIP).clear()
        self.driver.find_element(*self.INPUT_ZIP).send_keys(zip_code)
        return self

    def continue_to_overview(self):
        self.driver.find_element(*self.BTN_CONTINUE).click()
        return self

    def finish_order(self):
        self.wait.until(EC.element_to_be_clickable(self.BTN_FINISH)).click()

    def is_order_complete(self) -> bool:
        try:
            hdr = self.wait.until(
                EC.presence_of_element_located(self.LBL_COMPLETE))
            return "thank you" in hdr.text.lower()
        except Exception:
            return False

    def get_total(self) -> str:
        return self.wait.until(EC.presence_of_element_located(self.SUMMARY_TOTAL)).text
