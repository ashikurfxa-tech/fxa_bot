# config.py
import os
from dotenv import load_dotenv

# Load environment variables from.env file
load_dotenv()

# Telegram Configuration
BOT_TOKEN = os.getenv("BOT_TOKEN")

# API Keys
SMS_API_KEY = os.getenv("SMS_API_KEY")
CALL_API_KEY = os.getenv("CALL_API_KEY")
EMAIL_API_KEY = os.getenv("EMAIL_API_KEY")

# --- IMPORTANT: Add the missing keys below ---
# If you run the bot without these, it will throw errors.
# You can hardcode them here if you don't want to use a.env file for them:
PAYMENT_API_ID = os.getenv("PAYMENT_API_ID", "YOUR_PAYMENT_ID")
OWNER_ID = os.getenv("OWNER_ID", "123456789")
SUPPORT_CHAT = os.getenv("SUPPORT_CHAT", "@FXA_DARK_SUPPORT")

# Channel Links
CHANNEL_1 = os.getenv("CHANNEL_1", "https://t.me/mafia_cyber_world")
CHANNEL_2 = os.getenv("CHANNEL_2", "https://t.me/FXA_DARKBackup")
