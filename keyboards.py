# keyboards.py
from telegram import InlineKeyboardButton, InlineKeyboardMarkup
import config

def get_start_keyboard():
 """Returns the keyboard for the Join Channels step."""
 return InlineKeyboardMarkup([
 [
 InlineKeyboardButton("Join Channel 1", url=config.CHANNEL_1),
 InlineKeyboardButton("Join Channel 2", url=config.CHANNEL_2)
 ],
 [
 InlineKeyboardButton("✅ Verify", callback_data="verify")
 ]
 ])

def get_main_menu_keyboard():
 """Returns the main menu keyboard."""
 buttons = [
 [
 InlineKeyboardButton("📧 Gmail Info", callback_data="menu_gmail"),
 InlineKeyboardButton("📱 Number Info", callback_data="menu_number"),
 InlineKeyboardButton("💬 SMS Test", callback_data="menu_sms")
 ],
 [
 InlineKeyboardButton("📞 Call Test", callback_data="menu_call"),
 InlineKeyboardButton("📷 Camera Security", callback_data="menu_camera"),
 InlineKeyboardButton("💰 My Balance", callback_data="menu_balance")
 ],
 [
 InlineKeyboardButton("🎁 Refer & Earn", callback_data="menu_refer"),
 InlineKeyboardButton("🚀 Telegram Bonus", callback_data="menu_telegram"),
 InlineKeyboardButton("👤 My Profile", callback_data="menu_profile")
 ],
 [
 InlineKeyboardButton("📊 Usage History", callback_data="menu_history"),
 InlineKeyboardButton("🆘 Help & Support", callback_data="menu_help"),
 InlineKeyboardButton("⚙️ Settings", callback_data="menu_settings")
 ]
 ]
 return InlineKeyboardMarkup(buttons)

def get_back_button(text="Main Menu"):
 """Returns a generic back button."""
 return InlineKeyboardMarkup([
 [InlineKeyboardButton(text, callback_data="menu_main")]
 ])
