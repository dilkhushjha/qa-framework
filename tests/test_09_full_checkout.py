# tests/test_09_full_checkout.py
# Journey: Complete end-to-end purchase flow.
# Login → Add product → View cart → Fill checkout info → Place order → Confirm.

from config.settings import (
    PRODUCT_BACKPACK,
    CHECKOUT_FIRST, CHECKOUT_LAST, CHECKOUT_ZIP
)
from pages.checkout_page import CheckoutPage
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_full_checkout_completes_order(logged_in_driver):
    """
    GIVEN a logged-in user
    WHEN  they add a product, proceed through checkout, and finish
    THEN  they should see the order confirmation screen
    """
    # Step 1: Add product to cart
    inv = InventoryPage(logged_in_driver)
    inv.add_to_cart(PRODUCT_BACKPACK)
    assert inv.get_cart_count() == 1

    # Step 2: Go to cart and proceed to checkout
    inv.open_cart()
    cart = CartPage(logged_in_driver)
    assert cart.is_loaded()
    assert PRODUCT_BACKPACK in cart.get_item_names()
    cart.proceed_to_checkout()

    # Step 3: Fill in shipping info
    checkout = CheckoutPage(logged_in_driver)
    checkout.fill_info(CHECKOUT_FIRST, CHECKOUT_LAST, CHECKOUT_ZIP)
    checkout.continue_to_overview()

    # Step 4: Verify summary and finish
    assert "checkout-step-two" in logged_in_driver.current_url, \
        "Expected to be on the order overview page"

    checkout.finish_order()

    # Step 5: Confirm order complete
    assert checkout.is_order_complete(), \
        "Expected order confirmation screen, not found"


def test_checkout_total_is_shown(logged_in_driver):
    """
    GIVEN a user on the checkout overview page
    WHEN  the page loads
    THEN  a total price including tax should be shown
    """
    inv = InventoryPage(logged_in_driver)
    inv.add_to_cart(PRODUCT_BACKPACK)
    inv.open_cart()

    CartPage(logged_in_driver).proceed_to_checkout()

    checkout = CheckoutPage(logged_in_driver)
    checkout.fill_info(CHECKOUT_FIRST, CHECKOUT_LAST, CHECKOUT_ZIP)
    checkout.continue_to_overview()

    total = checkout.get_total()
    assert "total" in total.lower() and "$" in total, \
        f"Expected a dollar total on overview, got: '{total}'"
