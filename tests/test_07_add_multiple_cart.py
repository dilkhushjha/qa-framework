# tests/test_07_add_multiple_cart.py
# Journey: User adds multiple products and verifies the cart holds all of them.

from config.settings import PRODUCT_BACKPACK, PRODUCT_BIKE_LIGHT, PRODUCT_ONESIE
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


PRODUCTS_TO_ADD = [PRODUCT_BACKPACK, PRODUCT_BIKE_LIGHT, PRODUCT_ONESIE]


def test_badge_count_after_adding_three(logged_in_driver):
    """
    GIVEN a logged-in user
    WHEN  they add 3 different products
    THEN  the cart badge should show 3
    """
    inv = InventoryPage(logged_in_driver)
    for product in PRODUCTS_TO_ADD:
        inv.add_to_cart(product)

    count = inv.get_cart_count()
    assert count == 3, f"Expected badge count 3, got {count}"


def test_cart_holds_all_added_products(logged_in_driver):
    """
    GIVEN a logged-in user who adds 3 products
    WHEN  they open the cart
    THEN  all 3 products should appear in the cart
    """
    inv = InventoryPage(logged_in_driver)
    for product in PRODUCTS_TO_ADD:
        inv.add_to_cart(product)
    inv.open_cart()

    cart = CartPage(logged_in_driver)
    names = cart.get_item_names()

    assert cart.get_item_count() == 3, \
        f"Expected 3 items in cart, found {cart.get_item_count()}"

    for product in PRODUCTS_TO_ADD:
        assert product in names, \
            f"Product '{product}' missing from cart. Cart contains: {names}"
