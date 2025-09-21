import os
import json
from flask import Flask, send_from_directory, request, jsonify
from flask_cors import CORS
from flask_socketio import SocketIO
from dotenv import load_dotenv

from config import DEFAULT_STYLE
from redis_utils import initialize_redis
from timer_logic import (
    validate_sub_logic,
    add_random_time,
    add_time_for_event,
    start_countdown_thread
)
from mass_gift_logic import apply_mass_gift_rules
from websocket_handler import start_websocket

# ─────────────────────────────────────────────────────────────
# 🔧 App Initialization
# ─────────────────────────────────────────────────────────────

DIST_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "frontend", "dist"))
app = Flask(__name__, static_folder=DIST_DIR, static_url_path="")
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*")

# ─────────────────────────────────────────────────────────────
# ⚙️ Environment & Redis Setup
# ─────────────────────────────────────────────────────────────

load_dotenv()
r = initialize_redis()
paused_flag = {"paused": False}
start_websocket(r, socketio)

current_style = DEFAULT_STYLE.copy()

# ─────────────────────────────────────────────────────────────
# 🌐 Frontend Routes
# ─────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/<path:path>")
def serve_vue(path):
    file_path = os.path.join(app.static_folder, path)
    return send_from_directory(app.static_folder, path if os.path.exists(file_path) else "index.html")

@app.route("/assets/<path:path>")
def serve_assets(path):
    return send_from_directory(os.path.join(app.static_folder, "assets"), path)

# ─────────────────────────────────────────────────────────────
# 📡 API Routes
# ─────────────────────────────────────────────────────────────

@app.route("/timer")
def timer_embed():
    return send_from_directory(app.static_folder, "timer.html")

@app.route("/top")
def top_embed():
    return send_from_directory(app.static_folder, "top.html")

@app.route("/status", methods=["GET"])
def status():
    try:
        return {
            "redis_connected": r.ping(),
            "current_timer": int(r.get("subathon_timer") or 0)
        }
    except Exception as e:
        return {"error": str(e)}, 500

@app.route("/start_timer", methods=["POST"])
def start_timer():
    data = request.get_json()
    channel_id = data.get("channel_id")
    jwt_token = data.get("jwt_token")

    if not channel_id or not jwt_token:
        return {"error": "Missing credentials"}, 400

    r.set("channel_id", channel_id)
    r.set("jwt_token", jwt_token)

    start_websocket(r, socketio)
    start_countdown_thread(r, paused_flag)

    return {"message": "Timer started and WebSocket connected"}

@app.route("/reset_timer", methods=["POST"])
def reset_timer():
    r.set("subathon_timer", 3600)
    socketio.emit("timer_update", {"timer": 3600})
    return {"message": "Timer reset", "new_timer": 3600}

@app.route("/get_style", methods=["GET"])
def get_style():
    return jsonify(current_style)
    
@app.route("/set_styling", methods=["POST"])
def set_styling():
    data = request.get_json()
    for key in current_style:
        if key in data:
            value = data[key]
            if key == "font_size":
                if isinstance(value, (int, float)):
                    value = f"{value}px"
                elif isinstance(value, str):
                    value = value.replace(" ", "")
                    if not value.endswith(("px", "rem", "em")):
                        value = "24px"
                else:
                    value = "24px"
            current_style[key] = value
    socketio.emit("style_update", current_style)
    return jsonify({"status": "success"}), 200

@app.route("/set_sub_logic", methods=["POST"])
def set_sub_logic():
    try:
        logic = request.json.get("sub_logic", [])
        total = sum(option.get("chance", 0) for option in logic)
        if total != 100:
            return jsonify({"message": "Total chance must equal 100%"}), 400
        r.set("custom_sub_logic", json.dumps(logic))
        return jsonify({"message": "Subscription logic saved"})
    except Exception as e:
        return jsonify({"message": f"Error saving logic: {e}"}), 500

@app.route("/set_event_times", methods=["POST"])
def set_event_times():
    data = request.get_json()
    for key in ["tip_time", "follow_time", "raid_time", "bits_time"]:
        r.set(key, data.get(key, 0))
    return jsonify({"message": "Event times updated successfully"})

@app.route("/subscription", methods=["POST"])
def handle_subscription():
    mode = r.get("sub_mode") or "fixed"
    added = add_random_time(r) if mode == "random" else int(r.get("sub_time") or 60)
    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", current + added)
    socketio.emit("timer_update", {"timer": current + added})
    return {
        "message": f"Added {added} seconds!",
        "new_timer": current + added
    }

@app.route("/mass_gift", methods=["POST"])
def handle_mass_gift():
    count = int(request.json.get("count", 1))
    total, effects = apply_mass_gift_rules(r, count)

    # Emit visual effects for each rule
    for effect in effects:
        socketio.emit("mass_gift_effect", effect)

    # Emit updated timer value to frontend
    socketio.emit("timer_update", {"timer": int(r.get("subathon_timer") or 0)})

    return {
        "message": f"Added {total} seconds",
        "new_timer": int(r.get("subathon_timer") or 0)
    }

@app.route("/set_subscription_config", methods=["POST"])
def set_subscription_config():
    data = request.get_json()
    mode = data.get("mode")

    if mode == "fixed":
        r.set("sub_mode", "fixed")
        r.set("sub_time", int(data.get("time", 60)))
    elif mode == "random":
        logic = data.get("rules", [])
        total = sum(option.get("chance", 0) for option in logic)
        if total != 100:
            return jsonify({"message": "Total chance must equal 100%"}), 400
        r.set("sub_mode", "random")
        r.set("custom_sub_logic", json.dumps(logic))
    else:
        return jsonify({"message": "Invalid mode"}), 400

    return jsonify({"message": "Subscription config saved"})
    
@app.route("/get_subscription_mode", methods=["GET"])
def get_subscription_mode():
    mode = r.get("sub_mode") or "fixed"
    if mode == "fixed":
        time = int(r.get("sub_time") or 60)
        return jsonify({"mode": "fixed", "time": time})
    else:
        logic = json.loads(r.get("custom_sub_logic") or "[]")
        return jsonify({"mode": "random", "rules": logic})

@app.route("/graphics/profile", methods=["POST"])
def save_graphics_profile():
    data = request.get_json()
    name = data.get("name")
    config = data.get("config")

    if not name or not isinstance(config, dict):
        return {"error": "Invalid profile"}, 400

    profiles = json.loads(r.get("graphics_profiles") or "{}")
    profiles[name] = config
    r.set("graphics_profiles", json.dumps(profiles))
    return {"message": f"Profile '{name}' saved"}

@app.route("/graphics/profiles", methods=["GET"])
def get_graphics_profiles():
    profiles = json.loads(r.get("graphics_profiles") or "{}")
    return jsonify(profiles)

@app.route("/graphics/profile/<name>", methods=["DELETE"])
def delete_graphics_profile(name):
    profiles = json.loads(r.get("graphics_profiles") or "{}")
    if name in profiles:
        del profiles[name]
        r.set("graphics_profiles", json.dumps(profiles))
        return {"message": f"Profile '{name}' deleted"}
    return {"error": "Profile not found"}, 404
    
@app.route("/graphics/render")
def render_graphic():
    label = request.args.get("label")
    profiles = json.loads(r.get("graphics_profiles") or "{}")
    config = profiles.get(label)

    if not config:
        return "Graphic not found", 404

    return render_template("graphic.html", config=config)
    
@app.route("/get_mass_gift_rules", methods=["GET"])
def get_mass_gift_rules():
    rules = json.loads(r.get("mass_gift_rules") or "[]")
    return jsonify({"rules": rules})

@app.route("/get_mass_gift_thresholds", methods=["GET"])
def get_mass_gift_thresholds():
    rules = json.loads(r.get("mass_gift_thresholds") or "[]")
    return jsonify({"thresholds": rules})
    
@app.route("/set_mass_gift_config", methods=["POST"])
def set_mass_gift_config():
    data = request.get_json()
    r.set("mass_gift_rules", json.dumps(data.get("rules", [])))
    r.set("mass_gift_thresholds", json.dumps(data.get("thresholds", [])))
    return jsonify({"message": "Mass gift config saved"})

@app.route("/bits", methods=["POST"])
def handle_bits():
    bits = int(request.json.get("amount", 0))
    added = add_time_for_event(r, "bits", bits_amount=bits)
    current = int(r.get("subathon_timer") or 0)
    socketio.emit("timer_update", {"timer": current})
    return {"message": f"Added {added} seconds for {bits} bits!", "new_timer": current}

@app.route("/manual_add", methods=["POST"])
def manual_add():
    seconds = int(request.json.get("seconds", 0))
    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", current + seconds)
    return {"new_timer": current + seconds}
    
@app.route("/follow", methods=["POST"])
def handle_follow():
    added = int(r.get("follow_time") or 0)
    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", current + added)
    socketio.emit("timer_update", {"timer": current + added})
    return {"message": f"Added {added} seconds for follow!", "new_timer": current + added}

@app.route("/tip", methods=["POST"])
def handle_tip():
    added = int(r.get("tip_time") or 0)
    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", current + added)
    socketio.emit("timer_update", {"timer": current + added})
    return {"message": f"Added {added} seconds for tip!", "new_timer": current + added}
    
@app.route("/raid", methods=["POST"])
def handle_raid():
    added = int(r.get("raid_time") or 0)
    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", current + added)
    socketio.emit("timer_update", {"timer": current + added})
    return {"message": f"Added {added} seconds for raid!", "new_timer": current + added}
    
@app.route("/cheer", methods=["POST"])
def handle_cheer():
    added = int(r.get("cheer_time") or 0)
    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", current + added)
    socketio.emit("timer_update", {"timer": current + added})
    return {"message": f"Added {added} seconds for cheer!", "new_timer": current + added}

@app.route("/manual_remove", methods=["POST"])
def manual_remove():
    seconds = int(request.json.get("seconds", 0))
    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", max(current - seconds, 0))
    return {"new_timer": max(current - seconds, 0)}

@app.route("/pause", methods=["POST"])
def pause():
    paused_flag["paused"] = True
    return {"message": "Timer paused"}

@app.route("/resume", methods=["POST"])
def resume():
    paused_flag["paused"] = False
    return {"message": "Timer resumed"}

@app.route("/get_timer", methods=["GET"])
def get_timer():
    timer = r.get("subathon_timer") or 0
    return jsonify({"timer": int(timer)})

# ─────────────────────────────────────────────────────────────
# 🚀 Launch
# ─────────────────────────────────────────────────────────────

if __name__ == "__main__":
    socketio.run(app, host="127.0.0.1", port=5000)