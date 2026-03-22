# tests/test_05_sort_products.py
# Journey: User sorts the product catalogue and verifies the order is correct.

from pages.inventory_page import InventoryPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_sort_price_low_to_high(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  they sort by price low to high
    THEN  prices should be in ascending order
    """
    inv = InventoryPage(logged_in_driver).sort_products("lohi")
    prices = inv.get_all_prices()

    assert prices == sorted(prices), \
        f"Prices not in ascending order after lohi sort: {prices}"


def test_sort_price_high_to_low(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  they sort by price high to low
    THEN  prices should be in descending order
    """
    inv = InventoryPage(logged_in_driver).sort_products("hilo")
    prices = inv.get_all_prices()

    assert prices == sorted(prices, reverse=True), \
        f"Prices not in descending order after hilo sort: {prices}"


def test_sort_name_a_to_z(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  they sort A→Z
    THEN  product names should be in alphabetical order
    """
    inv = InventoryPage(logged_in_driver).sort_products("az")
    names = inv.get_all_product_names()

    assert names == sorted(names), \
        f"Names not in A→Z order: {names}"


def test_sort_name_z_to_a(logged_in_driver):
    """
    GIVEN a logged-in user on the inventory page
    WHEN  they sort Z→A
    THEN  product names should be in reverse alphabetical order
    """
    inv = InventoryPage(logged_in_driver).sort_products("za")
    names = inv.get_all_product_names()

    assert names == sorted(names, reverse=True), \
        f"Names not in Z→A order: {names}"
