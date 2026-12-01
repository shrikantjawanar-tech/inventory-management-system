
from flask import Flask, request, jsonify
from app.inventory import Inventory


def create_app():

    app = Flask(__name__)

    inventory = Inventory()

    @app.route("/")
    def home():
        return jsonify({
            "message": "Inventory Management System is running"
        })

    @app.route("/products", methods=["POST"])
    def add_product():

        data = request.get_json(silent=True) or {}

        try:
            product = inventory.add_product(
                data.get("name"),
                data.get("price"),
                data.get("quantity")
            )

            return jsonify(product), 201

        except (ValueError, TypeError) as error:
            return jsonify({"error": str(error)}), 400

    @app.route("/products", methods=["GET"])
    def get_products():
        return jsonify(inventory.get_products())

    @app.route("/products/<int:product_id>", methods=["PUT"])
    def update_product(product_id):

        data = request.get_json(silent=True) or {}

        try:
            product = inventory.update_quantity(
                product_id,
                data.get("quantity")
            )

            return jsonify(product)

        except (ValueError, TypeError) as error:
            return jsonify({"error": str(error)}), 400

    @app.route("/products/<int:product_id>", methods=["DELETE"])
    def delete_product(product_id):

        try:
            inventory.delete_product(product_id)
            return jsonify({"message": "Product deleted"})

        except ValueError as error:
            return jsonify({"error": str(error)}), 404

    @app.route("/products/<int:product_id>/stock")
    def check_stock(product_id):

        try:
            quantity = inventory.check_stock(product_id)
            return jsonify({"quantity": quantity})

        except ValueError as error:
            return jsonify({"error": str(error)}), 404

    @app.route("/products/alerts/low-stock")
    def low_stock():
        return jsonify(inventory.low_stock_alert())

    return app
