from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal
from typing import Dict, Iterable, List

from .product import Product, as_decimal


@dataclass
class CartItem:
    product: Product
    quantity: int = 0

    def add(self, amount: int) -> None:
        self.quantity += amount

    def remove(self, amount: int) -> None:
        self.quantity = max(0, self.quantity - amount)

    @property
    def subtotal(self) -> Decimal:
        return (self.product.price * self.quantity).quantize(Decimal("0.01"))

    @property
    def tax(self) -> Decimal:
        return (self.product.unit_tax() * self.quantity).quantize(Decimal("0.01"))

    @property
    def total(self) -> Decimal:
        return (self.subtotal + self.tax).quantize(Decimal("0.01"))


@dataclass
class Cart:
    items: Dict[str, CartItem] = field(default_factory=dict)

    def add_item(self, product: Product, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        current = self.items.get(product.sku)
        if current:
            current.add(quantity)
        else:
            self.items[product.sku] = CartItem(product=product, quantity=quantity)

    def remove_item(self, sku: str, quantity: int = 1) -> None:
        if quantity <= 0:
            raise ValueError("Quantity must be positive")

        if sku not in self.items:
            raise KeyError(f"Item with SKU {sku} not found in cart")

        self.items[sku].remove(quantity)
        if self.items[sku].quantity == 0:
            del self.items[sku]

    def clear(self) -> None:
        self.items.clear()

    def list_items(self) -> Iterable[CartItem]:
        return list(self.items.values())

    @property
    def subtotal(self) -> Decimal:
        total = sum(item.subtotal for item in self.items.values())
        return as_decimal(total)

    @property
    def tax_total(self) -> Decimal:
        total = sum(item.tax for item in self.items.values())
        return as_decimal(total)

    @property
    def total(self) -> Decimal:
        return as_decimal(self.subtotal + self.tax_total)

    def summary(self) -> List[dict]:
        return [
            {
                "sku": item.product.sku,
                "name": item.product.name,
                "quantity": item.quantity,
                "subtotal": item.subtotal,
                "tax": item.tax,
                "total": item.total,
            }
            for item in self.list_items()
        ]
