from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Optional

from .cart import Cart
from .inventory import Inventory
from .product import Product
from .receipt import ReceiptFormatter


def load_default_inventory() -> Inventory:
    data_path = Path(__file__).resolve().parent.parent / "data" / "products.json"
    return Inventory.from_json_file(data_path)


@dataclass
class POSApp:
    inventory: Inventory
    cart: Cart
    receipt_formatter: ReceiptFormatter

    @classmethod
    def with_default_catalog(cls) -> "POSApp":
        return cls(
            inventory=load_default_inventory(),
            cart=Cart(),
            receipt_formatter=ReceiptFormatter(),
        )

    def scan(self, sku: str, quantity: int = 1) -> None:
        product = self.inventory.find(sku)
        self.cart.add_item(product, quantity)

    def remove(self, sku: str, quantity: int = 1) -> None:
        self.cart.remove_item(sku, quantity)

    def checkout(self) -> str:
        return self.receipt_formatter.format(self.cart)

    def cart_summary(self) -> list[dict]:
        return self.cart.summary()

    def clear(self) -> None:
        self.cart.clear()


class POSCli:
    def __init__(self, app: Optional[POSApp] = None) -> None:
        self.app = app or POSApp.with_default_catalog()

    def run(self) -> None:
        print("Welcome to SMILE POS!")
        self._print_commands()
        while True:
            command = input("Command: ").strip().lower()
            if command in {"quit", "exit"}:
                break
            self._handle_command(command)

    def _print_commands(self) -> None:
        print("Commands: list, scan <sku> [qty], remove <sku> [qty], show, checkout, clear, quit")

    def _handle_command(self, command: str) -> None:
        if not command:
            return

        parts = command.split()
        action = parts[0]

        try:
            if action == "list":
                self._list_products()
            elif action == "scan":
                self._scan(parts)
            elif action == "remove":
                self._remove(parts)
            elif action == "show":
                self._show_cart()
            elif action == "checkout":
                print(self.app.checkout())
            elif action == "clear":
                self.app.clear()
                print("Cart cleared.")
            else:
                print("Unknown command.")
        except Exception as exc:  # pragma: no cover - CLI safeguard
            print(f"Error: {exc}")

    def _list_products(self) -> None:
        for product in self.app.inventory.list_products():
            print(f"{product.sku}: {product.name} - {product.price} (tax {product.tax_rate})")

    def _scan(self, parts: list[str]) -> None:
        if len(parts) < 2:
            print("Usage: scan <sku> [qty]")
            return
        sku = parts[1]
        quantity = int(parts[2]) if len(parts) > 2 else 1
        self.app.scan(sku, quantity)
        print(f"Added {quantity} of {sku} to cart.")

    def _remove(self, parts: list[str]) -> None:
        if len(parts) < 2:
            print("Usage: remove <sku> [qty]")
            return
        sku = parts[1]
        quantity = int(parts[2]) if len(parts) > 2 else 1
        self.app.remove(sku, quantity)
        print(f"Removed {quantity} of {sku} from cart.")

    def _show_cart(self) -> None:
        if not self.app.cart.items:
            print("Cart is empty.")
            return

        for item in self.app.cart.list_items():
            print(
                f"{item.product.name} x{item.quantity} "
                f"subtotal {item.subtotal} tax {item.tax} total {item.total}"
            )
        print(f"Subtotal: {self.app.cart.subtotal}")
        print(f"Tax: {self.app.cart.tax_total}")
        print(f"Total: {self.app.cart.total}")
