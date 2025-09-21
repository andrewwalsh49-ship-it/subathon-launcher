import logging
from timer_logic import add_random_time, add_time_for_event
from mass_gift_logic import apply_mass_gift_rules
from flask_socketio import SocketIO

# You’ll pass this in from websocket_handler.py
socketio: SocketIO = None

def set_socketio_instance(instance):
    global socketio
    socketio = instance

def handle_subscribe(event, r):
    gifted = event.get("gifted", False)
    count = int(event.get("amount", 1))

    if gifted and count > 1:
        total, effects = apply_mass_gift_rules(r, count)
        logging.info(f"Mass gift detected: {count} subs, {total} seconds added")
        for effect in effects:
            socketio.emit("mass_gift_effect", effect)
    else:
        added = add_random_time(r)
        logging.info(f"Single sub added {added} seconds")

def handle_follow(event, r):
    added = add_time_for_event(r, "follow")
    logging.info(f"Follow event added {added} seconds")

def handle_tip(event, r):
    amount = float(event.get("amount", 0))
    added = add_time_for_event(r, "tip", bits_amount=amount)
    logging.info(f"Tip of ${amount} added {added} seconds")

def handle_raid(event, r):
    added = add_time_for_event(r, "raid")
    logging.info(f"Raid event added {added} seconds")

def handle_host(event, r):
    logging.info("Host event received (no timer logic applied)")
    
def handle_cheer(event, r):
    amount = int(event.get("amount", 0))
    added = add_time_for_event(r, "cheer", bits_amount=amount)
    logging.info(f"Cheer of {amount} added {added} seconds")