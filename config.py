# config.py
import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Configuration
BOT_TOKEN = os.getenv("BOT_TOKEN")

# API Keys
SMS_API_KEY = os.getenv("SMS_API_KEY", "YOUR_SMS_KEY")
SMS_API_URL = os.getenv("SMS_API_URL", "https://api.smsprovider.com/send")
CALL_API_KEY = os.getenv("CALL_API_KEY", "YOUR_CALL_KEY")
PAYMENT_API_ID = os.getenv("PAYMENT_API_ID", "YOUR_PAYMENT_ID")

# Channel Links
CHANNEL_1 = "https://t.me/FXA_DARK"
CHANNEL_2 = "https://t.me/FXA_OFFICIAL"

# Bot Settings
OWNER_ID = int(os.getenv("OWNER_ID", "123456789"))
SUPPORT_CHAT = "@FXA_DARK_SUPPORT"
