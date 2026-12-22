# handlers.py
import logging
import time
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CallbackQueryHandler, CommandHandler, ContextTypes

from config import BOT_TOKEN, CHANNEL_1, CHANNEL_2, OWNER_ID
from keyboards import get_start_keyboard, get_main_menu_keyboard, get_back_button
from services import (
 send_sms_test,
 send_call_test,
 get_user_balance,
 get_camera_security,
 get_gmail_info,
 get_number_info,
 get_refer_earn
)

# Enable logging
logging.basicConfig(
 format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
 level=logging.INFO
)
logger = logging.getLogger(__name__)

# Global storage for user channel join status (In-memory for simplicity)
# In production, use a database (MongoDB/PostgreSQL)
user_status = {}

async def start_command(update: Update, context: ctx):
 """Handler for the /start command."""
 user_id = update.effective_user.id
 
 # Check if user has already joined channels (Simulated check)
 # In production, use the Telegram API 'getChatMember' endpoint
 
 # Initialize user status
 if user_id not in user_status:
 user_status[user_id] = "awaiting_join"
 
 if user_status[user_id] == "awaiting_join":
 await update.message.reply_text(
 "🔥 FXA DARK — MAIN MENU 🔥\n\n"
 "Please join both official channels to verify your account:",
 reply_markup=get_start_keyboard()
 )
 else:
 await update.message.reply_text(
 "🔥 FXA DARK — MAIN MENU 🔥\n\n"
 "Welcome back! Here is your main menu:",
 reply_markup=get_main_menu_keyboard()
 )

async def verify_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
 """Handler for the Verify button."""
 query = update.callback_query
 user_id = query.from_user.id
 await query.answer()

 # Simulate Verification Logic
 # In production, you must actually check if user is a member of both channels
 # using the channel ID and the getChatMember API
 
 try:
 # Force a check. If successful:
 user_status[user_id] = "verified"
 
 await query.edit_message_text(
 "✅ Verification Successful!\n\n"
 "You have access to all features.",
 reply_markup=get_main_menu_keyboard()
 )
 except Exception as e:
 logger.error(f"Verification failed for {user_id}: {e}")
 await query.edit_message_text(
 "❌ Verification Failed. Please ensure you have joined both channels and are a member.",
 reply_markup=get_start_keyboard()
 )

async def main_menu_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
 """Handler for navigating the main menu."""
 query = update.callback_query
 user_id = query.from_user.id
 await query.answer()

 if user_status.get(user_id) != "verified":
 await query.edit_message_text(
 "⚠️ Please verify your account first by joining the channels.",
 reply_markup=get_start_keyboard()
 )
 return

 data = query.data
 
 if data == "menu_main":
 await query.edit_message_text(
 "🔥 FXA DARK — MAIN MENU 🔥",
 reply_markup=get_main_menu_keyboard()
 )
 
 elif data == "menu_gmail":
 await get_gmail_info(update, context)
 
 elif data == "menu_number":
 await get_number_info(update, context)
 
 elif data == "menu_sms":
 await send_sms_test(update, context)
 
 elif data == "menu_call":
 await send_call_test(update, context)
 
 elif data == "menu_camera":
 await get_camera_security(update, context)
 
 elif data == "menu_balance":
 await get_user_balance(update, context) # This will now show "Coming Soon"
 
 elif data == "menu_refer":
 await get_refer_earn(update, context)
 
 elif data == "menu_telegram":
 await query.edit_message_text("🚀 Telegram Bonus: Use code FXA2026 for 50% bonus!")
 
 elif data == "menu_profile":
 await query.edit_message_text(
 f"👤 My Profile\n\n"
 f"ID: {user_id}\n"
 f"Username: @{query.from_user.username if query.from_user.username else 'None'}\n"
 f"Balance: Temp"
 )
 
 elif data == "menu_history":
 await query.edit_message_text(
 "📊 Usage History\n\n"
 "1. SMS Test - Today at 10:00 AM\n"
 "2. Number Info - Yesterday at 5:30 PM\n"
 "3. Call Test - 3 days ago"
 )
 
 elif data == "menu_help":
 await query.edit_message_text(
 "🆘 Help & Support\n\n"
 f"Contact: {SUPPORT_CHAT}\n\n"
 "For issues with channels or tools, contact support."
 )
 
 elif data == "menu_settings":
 await query.edit_message_text(
 "⚙️ Settings\n\n"
 "Language: Bengali (বাংলা)\n"
 "Currency: USD ($)\n\n"
 "Use the following command to change language:\n/language"
 )

def main():
 """Main entry point."""
 # Create the Application
 app = ApplicationBuilder().token(BOT_TOKEN).build()

 # Add handlers
 app.add_handler(CommandHandler("start", start_command))
 
 # Callback query handlers for buttons
 app.add_handler(CallbackQueryHandler(verify_callback, pattern="^verify$"))
 app.add_handler(CallbackQueryHandler(main_menu_callback, pattern="^menu_"))

 # Run the bot
 logger.info("Bot is starting...")
 app.run_polling()

if __name__ == "__main__":
 main()
