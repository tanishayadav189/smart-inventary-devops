
from flask import Flask, jsonify, request
import psycopg2
import os

app = Flask(__name__)

def get_db_connection():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "localhost"),
        database=os.getenv("DB_NAME", "inventory"),
        user=os.getenv("DB_USER", "admin"),
        password=os.getenv("DB_PASSWORD", "admin123")
    )

@app.route("/")
def home():
    return jsonify({
        "message": "Smart Inventory Management API",
        "status": "Running"
    })

@app.route("/products", methods=["GET"])
def get_products():
    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM products ORDER BY id")
    rows = cur.fetchall()

    cur.close()
    conn.close()

    return jsonify([
        {"id": row[0], "name": row[1], "quantity": row[2]}
        for row in rows
    ])

@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()

    conn = get_db_connection()
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO products (name, quantity) VALUES (%s, %s) RETURNING id",
        (data["name"], data["quantity"])
    )

    product_id = cur.fetchone()[0]
    conn.commit()

    cur.close()
    conn.close()

    return jsonify({
        "message": "Product added",
        "id": product_id
    }), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
