from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Iterable

from .cart import CartItem, Cart


class ReceiptFormatter:
    def __init__(self, store_name: str = "SMILE POS") -> None:
        self.store_name = store_name

    def format(self, cart: Cart) -> str:
        lines: list[str] = []
        lines.append(self.store_name)
        lines.append(datetime.now().strftime("%Y-%m-%d %H:%M"))
        lines.append("-" * 40)
        lines.append("Item                 Qty   Total")
        lines.append("-" * 40)

        for item in cart.list_items():
            lines.extend(self._format_line_item(item))

        lines.append("-" * 40)
        lines.append(self._format_total("Subtotal", cart.subtotal))
        lines.append(self._format_total("Tax", cart.tax_total))
        lines.append(self._format_total("Total", cart.total))
        lines.append("Thanks for shopping!")
        return "\n".join(lines)

    def _format_line_item(self, item: CartItem) -> Iterable[str]:
        name = item.product.name[:18]
        qty = f"{item.quantity:>3}"
        total = f"{item.total:>7}"
        line = f"{name:<20}{qty}  {total}"
        detail = f"    @ {item.product.price} + tax {item.product.unit_tax()}"
        return [line, detail]

    def _format_total(self, label: str, amount: Decimal) -> str:
        return f"{label:<20}{amount:>20}"
