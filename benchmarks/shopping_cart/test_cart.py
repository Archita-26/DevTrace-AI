"""
Test suite for ShoppingCart module.
3 tests pass, 1 test fails due to the tax calculation bug in calculate_total.
"""

import pytest
from benchmarks.shopping_cart.cart import ShoppingCart


def test_add_item_and_subtotal():
    cart = ShoppingCart()
    cart.add_item("Keyboard", 50.0, 2)
    cart.add_item("Mouse", 25.0, 1)
    assert cart.get_subtotal() == 125.0


def test_remove_item():
    cart = ShoppingCart()
    cart.add_item("Monitor", 200.0, 1)
    cart.add_item("Cable", 15.0, 2)
    assert cart.remove_item("Cable") is True
    assert cart.get_subtotal() == 200.0


def test_invalid_price_raises_error():
    cart = ShoppingCart()
    with pytest.raises(ValueError, match="Item price cannot be negative"):
        cart.add_item("Corrupted Item", -10.0, 1)


def test_calculate_total_with_discount_and_tax():
    cart = ShoppingCart()
    cart.add_item("Headphones", 100.0, 1)
    cart.apply_coupon(20.0)  # 20% discount -> discounted subtotal = 80.0

    # Tax is 10% (0.10)
    # Expected: Tax should be 10% of 80.0 = 8.0 -> Total = 88.0
    # Actual bug: Computes tax on 100.0 = 10.0 -> Total = 90.0 (Fails!)
    final_total = cart.calculate_total(tax_rate=0.10)
    assert final_total == 88.0
