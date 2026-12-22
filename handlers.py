
import logging

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
)

from config import (
    BOT_TOKEN,
    CHANNEL_1,
    CHANNEL_2,
    OWNER_ID,
    SUPPORT_CHAT,
)

from keyboards import (
    get_start_keyboard,
    get_main_menu_keyboard,
)

from services import (
    get_user_balance,
    get_camera_security,
    get_gmail_info,
    get_number_info,
    get_refer_earn,
)

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)

# In-memory verification status
user_status = {}


async def is_channel_member(bot, user_id):
    """Check actual membership in both required channels."""

    for channel in (CHANNEL_1, CHANNEL_2):
        try:
            member = await bot.get_chat_member(
                chat_id=channel,
                user_id=user_id,
            )

            if member.status not in ("member", "administrator", "creator"):
                return False

        except Exception as error:
            logger.error(
                "Channel membership check failed: %s",
                error,
            )
            return False

    return True


async def start_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    """Handle /start command."""

    user = update.effective_user

    if user is None or update.message is None:
        return

    user_id = user.id

    user_status[user_id] = "awaiting_join"

    await update.message.reply_text(
        "🔥 FXA NEXUS — MAIN MENU 🔥\n\n"
        "Please join both official channels "
        "and verify your membership.",
        reply_markup=get_start_keyboard(),
    )


async def verify_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    """Verify membership in both channels."""

    query = update.callback_query

    if query is None:
        return

    await query.answer()

    user_id = query.from_user.id

    verified = await is_channel_member(
        context.bot,
        user_id,
    )

    if verified:
        user_status[user_id] = "verified"

        await query.edit_message_text(
            "✅ Verification Successful!\n\n"
            "Your channel membership has been verified.\n"
            "Welcome to FXA NEXUS!",
            reply_markup=get_main_menu_keyboard(),
        )

    else:
        user_status[user_id] = "awaiting_join"

        await query.edit_message_text(
            "❌ Verification Failed!\n\n"
            "Please join both official channels "
            "and try again.",
            reply_markup=get_start_keyboard(),
        )


async def main_menu_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
):
    """Handle main menu navigation."""

    query = update.callback_query

    if query is None:
        return

    await query.answer()

    user_id = query.from_user.id

    # Check actual channel membership again
    if user_status.get(user_id) != "verified":
        await query.edit_message_text(
            "⚠️ Please verify your account first.",
            reply_markup=get_start_keyboard(),
        )
        return

    # Recheck membership before allowing access
    if not await is_channel_member(context.bot, user_id):
        user_status[user_id] = "awaiting_join"

        await query.edit_message_text(
            "❌ Channel membership verification required.",
            reply_markup=get_start_keyboard(),
        )
        return

    data = query.data

    if data == "menu_main":
        await query.edit_message_text(
            "🔥 FXA NEXUS — MAIN MENU 🔥",
            reply_markup=get_main_menu_keyboard(),
        )

    elif data == "menu_gmail":
        await get_gmail_info(update, context)

    elif data == "menu_number":
        await get_number_info(update, context)

    elif data == "menu_camera":
        await get_camera_security(update, context)

    elif data == "menu_balance":
        await get_user_balance(update, context)

    elif data == "menu_refer":
        await get_refer_earn(update, context)

    elif data in ("menu_sms", "menu_call"):
        await query.edit_message_text(
            "⚠️ This feature is currently unavailable."
        )

    elif data == "menu_telegram":
        await query.edit_message_text(
            "🚀 FXA NEXUS Telegram Services\n\n"
            "Official services will be listed here."
        )

    elif data == "menu_profile":
        username = query.from_user.username or "Not set"

        await query.edit_message_text(
            "👤 MY PROFILE\n\n"
            f"User ID: {user_id}\n"
            f"Username: @{username}\n"
            "Verification: Verified"
        )

    elif data == "menu_history":
        await query.edit_message_text(
            "📊 USAGE HISTORY\n\n"
            "No usage records available."
        )

    elif data == "menu_help":
        await query.edit_message_text(
            "🆘 HELP & SUPPORT\n\n"
            f"Support: {SUPPORT_CHAT}"
        )

    elif data == "menu_settings":
        await query.edit_message_text(
            "⚙️ SETTINGS\n\n"
            "Language: Bengali / English"
        )


def main():
    """Start Telegram bot."""

    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN is missing!")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(
        CommandHandler("start", start_command)
    )

    app.add_handler(
        CallbackQueryHandler(
            verify_callback,
            pattern="^verify$",
        )
    )

    app.add_handler(
        CallbackQueryHandler(
            main_menu_callback,
            pattern="^menu_",
        )
    )

    logger.info("FXA NEXUS bot is starting...")

    app.run_polling()


if __name__ == "__main__":
    main()
