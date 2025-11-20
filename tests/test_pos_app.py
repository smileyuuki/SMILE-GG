import re
from decimal import Decimal

from pos_app.cart import Cart
from pos_app.pos import POSApp
from pos_app.product import Product
from pos_app.receipt import ReceiptFormatter


SAMPLE_PRODUCTS = [
    {"sku": "AA", "name": "Sample", "price": 1.50, "tax_rate": 0.1},
    {"sku": "BB", "name": "Second", "price": 2.00, "tax_rate": 0.0},
]


def test_add_and_remove_items():
    app = POSApp.with_default_catalog()
    sku = app.inventory.list_products()[0].sku

    app.scan(sku)
    app.scan(sku, 2)
    assert app.cart.items[sku].quantity == 3

    app.remove(sku, 2)
    assert app.cart.items[sku].quantity == 1


def test_cart_totals_rounding():
    product = Product.from_dict(SAMPLE_PRODUCTS[0])
    cart = Cart()
    cart.add_item(product, 3)

    assert cart.subtotal == Decimal("4.50")
    assert cart.tax_total == Decimal("0.45")
    assert cart.total == Decimal("4.95")


def test_receipt_format():
    app = POSApp.with_default_catalog()
    items = app.inventory.list_products()[:2]

    for product in items:
        app.scan(product.sku)

    receipt = app.checkout()
    formatter = ReceiptFormatter()
    assert formatter.store_name in receipt
    for product in items:
        assert product.name.split()[0] in receipt

    assert re.search(r"Total\s+\d+\.\d{2}", receipt)
