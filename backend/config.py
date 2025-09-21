import os
from dotenv import load_dotenv

load_dotenv()  # Load .env file into environment

# Redis
REDIS_PATH = os.path.join("backend", "redis", "redis-server.exe")
APP_PATH = os.path.join("backend", "app.py")
FLASK_PORT = 5000
REDIS_HOST = "localhost"

# StreamElements
CHANNEL_ID = os.getenv("CHANNEL_ID")
JWT_TOKEN = os.getenv("JWT_TOKEN")

# Event Times
FOLLOW_TIME = int(os.getenv("FOLLOW_TIME", 60))
TIP_TIME = int(os.getenv("TIP_TIME", 60))
RAID_TIME = int(os.getenv("RAID_TIME", 120))

# Styling Defaults (optional)
DEFAULT_STYLE = {
    "font_size": os.getenv("FONT_SIZE", "24px"),
    "text_color": os.getenv("TEXT_COLOR", "#ffffff"),
    "bg_color": os.getenv("BG_COLOR", "#000000"),
    "alignment": os.getenv("ALIGNMENT", "center"),
    "font_family": os.getenv("FONT_FAMILY", "Arial"),
    "transparent_bg": os.getenv("TRANSPARENT_BG", "False").lower() == "true"
}