from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

db_config = {
    "host": os.getenv("DB_HOST", "db"),
    "user": os.getenv("DB_USER", "guestuser"),
    "password": os.getenv("DB_PASSWORD", "guestpass"),
    "database": os.getenv("DB_NAME", "guestbook")
}

@app.route("/messages", methods=["GET"])
def get_messages():
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM messages ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    return jsonify(rows)

@app.route("/messages", methods=["POST"])
def add_message():
    data = request.json
    conn = mysql.connector.connect(**db_config)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO messages (name, message) VALUES (%s, %s)", 
                   (data["name"], data["message"]))
    conn.commit()
    conn.close()
    return jsonify({"status": "Message added!"}), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

