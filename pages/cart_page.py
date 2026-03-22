# pages/cart_page.py
from config.settings import TIMEOUT
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class CartPage:
    CART_ITEMS = (By.CLASS_NAME, "cart_item")
    ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    ITEM_QTY = (By.CLASS_NAME, "cart_quantity")
    BTN_CHECKOUT = (By.ID,         "checkout")
    BTN_CONTINUE = (By.ID,         "continue-shopping")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, TIMEOUT)

    def is_loaded(self) -> bool:
        return "/cart" in self.driver.current_url

    def get_item_count(self) -> int:
        return len(self.driver.find_elements(*self.CART_ITEMS))

    def get_item_names(self) -> list:
        return [
            item.find_element(By.CLASS_NAME, "inventory_item_name").text
            for item in self.driver.find_elements(*self.CART_ITEMS)
        ]

    def proceed_to_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self.BTN_CHECKOUT)).click()
