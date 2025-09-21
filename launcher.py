import subprocess
import time
import webbrowser
import os
from backend.config import REDIS_PATH, APP_PATH, FLASK_PORT

# Start Redis
subprocess.Popen([REDIS_PATH])

# Wait briefly to ensure Redis is running
time.sleep(2)

# Start Flask
subprocess.Popen(["python", APP_PATH])

# Wait briefly to ensure Flask is up
time.sleep(3)

# Open browser
webbrowser.open(f"http://127.0.0.1:{FLASK_PORT}")