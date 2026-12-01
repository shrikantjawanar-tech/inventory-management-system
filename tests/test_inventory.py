
from app.inventory import Inventory


def test_add_product():
    inventory = Inventory()

    product = inventory.add_product("Laptop", 50000, 10)

    assert product["name"] == "Laptop"
    assert product["price"] == 50000
    assert product["quantity"] == 10


def test_view_products():
    inventory = Inventory()

    inventory.add_product("Laptop", 50000, 10)
    products = inventory.get_products()

    assert len(products) == 1
    assert products[0]["name"] == "Laptop"


def test_update_quantity():
    inventory = Inventory()

    product = inventory.add_product("Mouse", 500, 10)

    updated = inventory.update_quantity(product["id"], 20)

    assert updated["quantity"] == 20


def test_delete_product():
    inventory = Inventory()

    product = inventory.add_product("Keyboard", 1000, 5)

    inventory.delete_product(product["id"])

    assert len(inventory.get_products()) == 0


def test_check_stock():
    inventory = Inventory()

    product = inventory.add_product("Monitor", 12000, 8)

    quantity = inventory.check_stock(product["id"])

    assert quantity == 8


def test_low_stock_alert():
    inventory = Inventory()

    inventory.add_product("Laptop", 50000, 10)
    inventory.add_product("Mouse", 500, 2)

    alerts = inventory.low_stock_alert()

    assert len(alerts) == 1
    assert alerts[0]["name"] == "Mouse"
