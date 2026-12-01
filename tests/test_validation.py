
import pytest
from app.inventory import Inventory


def test_empty_product_name():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.add_product("", 1000, 5)


def test_invalid_price():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.add_product("Laptop", -500, 5)


def test_zero_price():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.add_product("Laptop", 0, 5)


def test_negative_quantity():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.add_product("Laptop", 50000, -5)


def test_update_non_existing_product():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.update_quantity(100, 10)


def test_delete_non_existing_product():
    inventory = Inventory()

    with pytest.raises(ValueError):
        inventory.delete_product(100)
