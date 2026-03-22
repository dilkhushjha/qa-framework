# tests/test_06_add_to_cart.py
# Journey: User adds a single product to the cart.

from config.settings import PRODUCT_BACKPACK
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_cart_badge_updates_on_add(logged_in_driver):
    """
    GIVEN a logged-in user with an empty cart
    WHEN  they add one product
    THEN  the cart badge should show 1
    """
    inv = InventoryPage(logged_in_driver)
    assert inv.is_cart_empty(), "Cart should be empty at test start"

    inv.add_to_cart(PRODUCT_BACKPACK)

    assert inv.get_cart_count() == 1, \
        f"Expected cart count 1, got {inv.get_cart_count()}"


def test_cart_contains_added_product(logged_in_driver):
    """
    GIVEN a logged-in user who adds a product
    WHEN  they navigate to the cart
    THEN  the cart should contain that product
    """
    inv = InventoryPage(logged_in_driver)
    inv.add_to_cart(PRODUCT_BACKPACK)
    inv.open_cart()

    cart = CartPage(logged_in_driver)
    assert cart.is_loaded(), "Expected to be on the cart page"

    names = cart.get_item_names()
    assert PRODUCT_BACKPACK in names, \
        f"Expected '{PRODUCT_BACKPACK}' in cart, found: {names}"


def test_cart_item_count_matches(logged_in_driver):
    """
    GIVEN a logged-in user who adds one product
    WHEN  they open the cart
    THEN  the cart should show exactly 1 item
    """
    inv = InventoryPage(logged_in_driver)
    inv.add_to_cart(PRODUCT_BACKPACK)
    inv.open_cart()

    count = CartPage(logged_in_driver).get_item_count()
    assert count == 1, f"Expected 1 item in cart, found {count}"
