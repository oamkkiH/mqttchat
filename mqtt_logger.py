import json
import mysql.connector
import paho.mqtt.client as mqtt
import os

from dotenv import load_dotenv
load_dotenv("/home/ubuntu/mqtt-chat/.env")

# Yhdistä MySQL-tietokantaan
db = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST", "localhost"),
    user=os.getenv("MYSQL_USER", "tk_user"),
    password=os.getenv("MYSQL_PASSWORD", ""),
    database=os.getenv("MYSQL_DATABASE", "mqtt_chat"),
    ssl_disabled=True
)

cursor = db.cursor()

def on_connect(client, userdata, flags, rc):
    print("Connected to MQTT broker")
    client.subscribe("chat/messages")

def on_message(client, userdata, msg):
    try:
        data = json.loads(msg.payload.decode())
        nickname = data.get("nickname", "")
        message = data.get("text", "")
        client_id = data.get("clientId", "")

        cursor.execute(
            "INSERT INTO messages (nickname, message, client_id) VALUES (%s, %s, %s)",
            (nickname, message, client_id)
        )
        db.commit()

        print(f"Saved: {nickname}: {message}")

    except Exception as e:
        print("Error:", e)

client = mqtt.Client()
client.on_connect = on_connect
client.on_message = on_message

client.connect("localhost", 1883, 60)
client.loop_forever()
