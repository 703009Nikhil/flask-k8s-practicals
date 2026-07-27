import os
import mysql.connector
from flask import Flask, jsonify

app = Flask(__name__)

# Home route
@app.route("/")
def home():
    return "Flask app is running!"

# DB test route
@app.route("/dbtest")
def dbtest():
    try:
        conn = mysql.connector.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ.get("DB_PASSWORD", "rootpass"),
            database=os.environ.get("DB_NAME", "flaskdb")
        )
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        return "DB connection successful!"
    except Exception as e:
        return f"DB connection failed: {e}"

# 🔹 New route to fetch data from users table
@app.route("/users")
def get_users():
    try:
        conn = mysql.connector.connect(
            host=os.environ.get("DB_HOST", "localhost"),
            user=os.environ.get("DB_USER", "root"),
            password=os.environ.get("DB_PASSWORD", "rootpass"),
            database=os.environ.get("DB_NAME", "flaskdb")
        )
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT id, name, email FROM users;")
        rows = cursor.fetchall()
        return jsonify(rows)
    except Exception as e:
        return f"Error fetching users: {e}"

# Run Flask server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
