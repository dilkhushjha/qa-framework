# tests/test_04_product_listing.py
# Journey: Inventory page shows the correct product catalogue.

from config.settings import PRODUCT_BACKPACK, PRODUCT_BIKE_LIGHT, PRODUCT_ONESIE
from pages.inventory_page import InventoryPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


EXPECTED_PRODUCT_COUNT = 6  # saucedemo always shows 6 products


def test_inventory_has_correct_count(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  the page loads
    THEN  exactly 6 products should be displayed
    """
    count = InventoryPage(logged_in_driver).get_product_count()
    assert count == EXPECTED_PRODUCT_COUNT, \
        f"Expected {EXPECTED_PRODUCT_COUNT} products, found {count}"


def test_inventory_contains_expected_products(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  the page loads
    THEN  key products should be present in the listing
    """
    names = InventoryPage(logged_in_driver).get_all_product_names()

    for expected in [PRODUCT_BACKPACK, PRODUCT_BIKE_LIGHT, PRODUCT_ONESIE]:
        assert expected in names, \
            f"Expected product '{expected}' not found. Available: {names}"


def test_products_have_prices(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  the page loads
    THEN  all products should have a price greater than zero
    """
    prices = InventoryPage(logged_in_driver).get_all_prices()

    assert len(prices) == EXPECTED_PRODUCT_COUNT, \
        f"Expected {EXPECTED_PRODUCT_COUNT} prices, found {len(prices)}"

    for price in prices:
        assert price > 0, f"Found a product with invalid price: {price}"
