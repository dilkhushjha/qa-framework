# pages/inventory_page.py
from config.settings import TIMEOUT
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.common.by import By
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class InventoryPage:
    # ── Selectors ─────────────────────────────────────────────────────────────
    PAGE_TITLE = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    MENU_BTN = (By.ID,         "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID,         "logout_sidebar_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def is_loaded(self) -> bool:
        try:
            self.wait.until(EC.presence_of_element_located(self.PAGE_TITLE))
            return "inventory" in self.driver.current_url
        except Exception:
            return False

    def get_product_count(self) -> int:
        return len(self.driver.find_elements(*self.ITEMS))

    def get_all_product_names(self) -> list:
        return [el.text for el in self.driver.find_elements(*self.ITEM_NAME)]

    def get_all_prices(self) -> list:
        """Returns list of float prices in current sort order."""
        return [
            float(el.text.replace("$", ""))
            for el in self.driver.find_elements(*self.ITEM_PRICE)
        ]

    def _find_item_button(self, product_name: str):
        """Locate the Add/Remove button for a named product."""
        for item in self.driver.find_elements(*self.ITEMS):
            if item.find_element(By.CLASS_NAME, "inventory_item_name").text == product_name:
                return item.find_element(By.TAG_NAME, "button")
        raise ValueError(
            f"Product '{product_name}' not found on inventory page")

    def add_to_cart(self, product_name: str):
        self._find_item_button(product_name).click()
        return self

    def remove_from_cart(self, product_name: str):
        self._find_item_button(product_name).click()
        return self

    def get_cart_count(self) -> int:
        try:
            return int(self.driver.find_element(*self.CART_BADGE).text)
        except Exception:
            return 0

    def is_cart_empty(self) -> bool:
        return len(self.driver.find_elements(*self.CART_BADGE)) == 0

    def open_cart(self):
        self.wait.until(EC.element_to_be_clickable(self.CART_LINK)).click()

    def sort_products(self, option: str):
        """Options: 'az', 'za', 'lohi', 'hilo'"""
        Select(self.wait.until(EC.presence_of_element_located(
            self.SORT_DROPDOWN))).select_by_value(option)
        return self

    def open_menu(self):
        self.wait.until(EC.element_to_be_clickable(self.MENU_BTN)).click()
        return self

    def logout(self):
        self.open_menu()
        self.wait.until(EC.element_to_be_clickable(self.LOGOUT_LINK)).click()
