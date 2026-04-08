from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

DATA_PATH = os.path.join(os.getcwd(), "data", "customers.json")


def load_customers():
    try:
        with open(DATA_PATH, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


@app.route("/api/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/api/customers", methods=["GET"])
def get_customers():
    customers = load_customers()

    try:
        page = int(request.args.get("page", 1))
        limit = int(request.args.get("limit", 10))
    except ValueError:
        return jsonify({"error": "Invalid page or limit"}), 400

    if page < 1 or limit < 1:
        return jsonify({"error": "page and limit must be >= 1"}), 400

    total = len(customers)

    start = (page - 1) * limit
    end = start + limit
    paginated_data = customers[start:end]

    return (
        jsonify({"data": paginated_data, "total": total, "page": page, "limit": limit}),
        200,
    )


@app.route("/api/customers/<customer_id>", methods=["GET"])
def get_customer_by_id(customer_id):
    customers = load_customers()

    customer = next((c for c in customers if c.get("customer_id") == customer_id), None)

    if not customer:
        return jsonify({"error": "Customer not found"}), 404

    return jsonify({"data": customer}), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
