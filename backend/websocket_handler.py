import websocket
import json
import uuid
import os
import threading
import time

from config import CHANNEL_ID, JWT_TOKEN
from event_handlers import (
    set_socketio_instance,
    handle_subscribe,
    handle_follow,
    handle_tip,
    handle_raid,
    handle_host
)

# ─────────────────────────────────────────────────────────────
# 🔌 WebSocket Lifecycle
# ─────────────────────────────────────────────────────────────

def on_error(ws, error):
    print(f"WebSocket error: {error}")

def on_close(ws, close_status_code, close_msg):
    print(f"WebSocket closed: {close_status_code} - {close_msg}")

def on_message(ws, message, r):
    try:
        data = json.loads(message)
        event = data.get("data", {}).get("event", {})
        topic = data.get("topic")

        if topic == "channel.subscribe":
            handle_subscribe(event, r)
        elif topic == "channel.follow":
            handle_follow(event, r)
        elif topic == "channel.tip":
            handle_tip(event, r)
        elif topic == "channel.raid":
            handle_raid(event, r)
        elif topic == "channel.host":
            handle_host(event, r)
    except Exception as e:
        print(f"Error handling message: {e}")

def on_open(ws, r):
    print("Connected to StreamElements Astro")

    channel_id = CHANNEL_ID or r.get("channel_id")
    jwt_token = JWT_TOKEN or r.get("jwt_token")

    if not channel_id or not jwt_token:
        print("Missing CHANNEL_ID or JWT_TOKEN. WebSocket subscription aborted.")
        return

    topics = [
        "channel.subscribe",
        "channel.follow",
        "channel.tip",
        "channel.host",
        "channel.raid"
    ]

    for topic in topics:
        subscribe_message = {
            "type": "subscribe",
            "nonce": str(uuid.uuid4()),
            "data": {
                "topic": topic,
                "room": channel_id,
                "token": jwt_token,
                "token_type": "jwt"
            }
        }
        ws.send(json.dumps(subscribe_message))
        print(f"Subscribed to {topic}")

# ─────────────────────────────────────────────────────────────
# 🚀 WebSocket Entry Point
# ─────────────────────────────────────────────────────────────

def start_websocket(r, socketio):
    set_socketio_instance(socketio)
    url = "wss://realtime.streamelements.com/socket"

    def connect():
        while True:
            try:
                ws = websocket.WebSocketApp(
                    url,
                    on_open=lambda ws: on_open(ws, r),
                    on_message=lambda ws, msg: on_message(ws, msg, r),
                    on_error=on_error,
                    on_close=on_close
                )
                ws.run_forever()
            except Exception as e:
                print(f"Websocket error: {e}")
                time.sleep(5)

    threading.Thread(target=connect, daemon=True).start()