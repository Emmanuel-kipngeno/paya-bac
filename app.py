from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
import os

app = Flask(__name__)
CORS(app)

DATABASE = "logins.db"


def connect_db():
    conn = sqlite3.connect(DATABASE, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn


# create table if it doesn't exist
def init_db():
    conn = connect_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS logins (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            amount TEXT,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()


init_db()


@app.route("/")
def home():
    return jsonify({"message": "Backend running"})


# LOGIN API
@app.route("/login", methods=["POST"])
def login():

    data = request.json

    amount = data.get("amount")
    password = data.get("password")

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO logins (amount,password) VALUES (?,?)",
        (amount, password)
    )

    conn.commit()
    conn.close()

    return jsonify({"message": "Login stored"})


# DASHBOARD API
@app.route("/logins", methods=["GET"])
def get_logins():

    conn = connect_db()

    rows = conn.execute(
        "SELECT * FROM logins ORDER BY id DESC"
    ).fetchall()

    results = []

    for row in rows:
        results.append(dict(row))

    conn.close()

    return jsonify(results)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)