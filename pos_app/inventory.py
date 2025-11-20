from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

from .product import Product


class Inventory:
    def __init__(self, products: Dict[str, Product] | None = None) -> None:
        self.products: Dict[str, Product] = products or {}

    @classmethod
    def from_json_file(cls, path: str | Path) -> "Inventory":
        file_path = Path(path)
        data = json.loads(file_path.read_text())
        products = {item["sku"]: Product.from_dict(item) for item in data["products"]}
        return cls(products)

    def list_products(self) -> list[Product]:
        return list(self.products.values())

    def find(self, sku: str) -> Product:
        try:
            return self.products[sku]
        except KeyError as exc:
            raise KeyError(f"SKU {sku} not found") from exc
