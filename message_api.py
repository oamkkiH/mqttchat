from flask import Flask, jsonify
import mysql.connector
import os

app = Flask(__name__)

# MySQL-yhteys
def get_db():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST", "localhost"),
        user=os.getenv("MYSQL_USER", "tk_user"),
        password=os.getenv("MYSQL_PASSWORD", ""),
        database=os.getenv("MYSQL_DATABASE", "mqtt_chat"),
        ssl_disabled=True
    )

@app.get("/messages")
def get_messages():
    db = get_db()
    cursor = db.cursor(dictionary=True)

    cursor.execute("""
        SELECT nickname, message, created_at
        FROM messages
        ORDER BY id DESC
        LIMIT 10
    """)

    rows = cursor.fetchall()
    cursor.close()
    db.close()

    # Käännä järjestys niin uusin viimeiseksi
    return jsonify(rows[::-1])

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001)
