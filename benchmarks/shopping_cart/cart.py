"""
Shopping Cart & Inventory Module for DevTrace AI Benchmarking.
Handles items, discounts, and order taxation with a deliberate business logic bug.
"""

from typing import List, Dict, Any


class ShoppingCart:
    """Manages shopping cart items, coupons, and final price calculation."""

    def __init__(self):
        self.items: List[Dict[str, Any]] = []
        self.discount_percent: float = 0.0

    def add_item(self, name: str, price: float, quantity: int = 1) -> None:
        """Adds an item with quantity to the shopping cart."""
        if price < 0:
            raise ValueError("Item price cannot be negative")
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")

        for item in self.items:
            if item["name"] == name:
                item["quantity"] += quantity
                return

        self.items.append({"name": name, "price": price, "quantity": quantity})

    def remove_item(self, name: str) -> bool:
        """Removes an item from cart by name."""
        for i, item in enumerate(self.items):
            if item["name"] == name:
                self.items.pop(i)
                return True
        return False

    def apply_coupon(self, discount_percent: float) -> None:
        """Applies a store discount percentage (0 to 100)."""
        if not (0 <= discount_percent <= 100):
            raise ValueError("Discount percent must be between 0 and 100")
        self.discount_percent = discount_percent

    def get_subtotal(self) -> float:
        """Computes raw subtotal without discount or tax."""
        return sum(item["price"] * item["quantity"] for item in self.items)

    def calculate_total(self, tax_rate: float = 0.05) -> float:
        """
        Calculates the final payable total after applying discount and sales tax.

        BUG: Currently calculates sales tax on the raw undiscounted subtotal
        instead of calculating tax on the discounted subtotal!
        Expected Formula:
            discounted_subtotal = subtotal - (subtotal * (discount_percent / 100))
            tax = discounted_subtotal * tax_rate
            total = discounted_subtotal + tax
        """
        subtotal = self.get_subtotal()
        discount_amount = subtotal * (self.discount_percent / 100.0)
        discounted_subtotal = subtotal - discount_amount

        # BUG: Calculating tax on pre-discount subtotal
        tax = discounted_subtotal * tax_rate

        return round(discounted_subtotal + tax, 2)
