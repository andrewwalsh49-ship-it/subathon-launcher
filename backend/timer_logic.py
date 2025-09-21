import json
import random
import time
import os
import threading

def validate_sub_logic(logic):
    try:
        total = sum(float(item["weight"]) for item in logic)
        return round(total, 2) == 100.0
    except Exception:
        return False

def add_random_time(r):
    logic_json = r.get("custom_sub_logic")
    if not logic_json:
        return 0  # fallback if no logic is set

    logic = json.loads(logic_json)
    roll = random.randint(1, 100)
    cumulative = 0

    for option in logic:
        cumulative += option["chance"]
        if roll <= cumulative:
            current = int(r.get("subathon_timer") or 0)
            r.set("subathon_timer", current + option["time"])
            return option["time"]

    return 0


def add_time_for_event(r, event_type, bits_amount=0):
    time_map = {
        "follow": int(os.getenv("FOLLOW_TIME", r.get("follow_time") or 30)),
        "tip": int(os.getenv("TIP_TIME", r.get("tip_time") or 90)),
        "raid": int(os.getenv("RAID_TIME", r.get("raid_time") or 120)),
        "bits": int(os.getenv("BITS_TIME", r.get("bits_time") or 1))  # time per bit
    }

    if event_type == "bits":
        added = bits_amount * time_map["bits"]
    else:
        added = time_map.get(event_type, 0)

    current = int(r.get("subathon_timer") or 0)
    r.set("subathon_timer", current + added)
    print(f"Added {added} seconds for {event_type}")
    return added

def countdown_timer(r, paused_flag):
    while True:
        if not paused_flag["paused"]:
            try:
                r.set("subathon_timer", max(current - 1, 0))
                socketio.emit("timer_update", {"timer": max(current - 1, 0)})
            except Exception as e:
                print(f"Countdown error: {e}")
        time.sleep(1)

def start_countdown_thread(r, paused_flag):
    threading.Thread(target=countdown_timer, args=(r, paused_flag), daemon=True).start()