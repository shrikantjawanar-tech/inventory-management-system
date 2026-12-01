class Inventory:

    def __init__(self):
        self.products = {}
        self.next_id = 1

    def add_product(self, name, price, quantity):

        if not name:
            raise ValueError("Product name is required")

        if price <= 0:
            raise ValueError("Price must be greater than zero")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        product = {
            "id": self.next_id,
            "name": name,
            "price": price,
            "quantity": quantity
        }

        self.products[self.next_id] = product
        self.next_id += 1

        return product

    def get_products(self):
        return list(self.products.values())

    def update_quantity(self, product_id, quantity):

        if product_id not in self.products:
            raise ValueError("Product not found")

        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.products[product_id]["quantity"] = quantity

        return self.products[product_id]

    def delete_product(self, product_id):

        if product_id not in self.products:
            raise ValueError("Product not found")

        del self.products[product_id]

    def check_stock(self, product_id):

        if product_id not in self.products:
            raise ValueError("Product not found")

        return self.products[product_id]["quantity"]

    def low_stock_alert(self, limit=5):

        return [
            product for product in self.products.values()
            if product["quantity"] <= limit
        ]