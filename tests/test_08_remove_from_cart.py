# tests/test_08_remove_from_cart.py
# Journey: User adds a product then removes it — cart should be empty again.

from config.settings import PRODUCT_BACKPACK, PRODUCT_BIKE_LIGHT
from pages.inventory_page import InventoryPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_remove_clears_badge(logged_in_driver):
    """
    GIVEN a user who adds one product
    WHEN  they remove that product
    THEN  the cart badge should disappear
    """
    inv = InventoryPage(logged_in_driver)
    inv.add_to_cart(PRODUCT_BACKPACK)
    assert inv.get_cart_count() == 1, "Setup: expected 1 item in cart"

    inv.remove_from_cart(PRODUCT_BACKPACK)
    assert inv.is_cart_empty(), "Cart badge should be gone after removing the only item"


def test_remove_one_keeps_others(logged_in_driver):
    """
    GIVEN a user who adds two products
    WHEN  they remove one
    THEN  the cart badge should show 1 (not 0)
    AND   the remaining product should still be in the cart
    """
    inv = InventoryPage(logged_in_driver)
    inv.add_to_cart(PRODUCT_BACKPACK)
    inv.add_to_cart(PRODUCT_BIKE_LIGHT)
    assert inv.get_cart_count() == 2, "Setup: expected 2 items in cart"

    inv.remove_from_cart(PRODUCT_BACKPACK)

    assert inv.get_cart_count() == 1, \
        f"Expected 1 item left, got {inv.get_cart_count()}"
