from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal


def as_decimal(value: float | int | str) -> Decimal:
    """Convert primitive values to a 2-decimal-place ``Decimal`` suitable for currency."""
    amount = Decimal(str(value))
    return amount.quantize(Decimal("0.01"))


@dataclass(frozen=True)
class Product:
    sku: str
    name: str
    price: Decimal
    tax_rate: Decimal

    @classmethod
    def from_dict(cls, data: dict[str, str | float | int]) -> "Product":
        return cls(
            sku=str(data["sku"]),
            name=str(data["name"]),
            price=as_decimal(data["price"]),
            tax_rate=as_decimal(data.get("tax_rate", 0)),
        )

    def unit_tax(self) -> Decimal:
        return (self.price * self.tax_rate).quantize(Decimal("0.01"))

    def unit_price_with_tax(self) -> Decimal:
        return (self.price + self.unit_tax()).quantize(Decimal("0.01"))
