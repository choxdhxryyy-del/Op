import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters, CallbackContext
import openai

# === Yaha apna khud ka Token dalna ===
TELEGRAM_BOT_TOKEN = "7451412892:AAGMt-KHnfZq-dgic3FyruBbETg50RKigCY"
OPENAI_API_KEY = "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"

openai.api_key = OPENAI_API_KEY

# Logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Reply buttons
main_keyboard = ReplyKeyboardMarkup(
    [["Chat"], ["Help", "Stop"]],
    resize_keyboard=True
)

# Active users ka dict
active_users = {}

# /start command
def start(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    active_users[user_id] = True
    update.message.reply_text("👋 Namaste! Mai aapka ChatGPT bot hoon.\n\nMujhse baat karne ke liye niche buttons ka use kijiye.", reply_markup=main_keyboard)

# /help command
def help_command(update: Update, context: CallbackContext) -> None:
    update.message.reply_text("ℹ️ Commands:\n/start - Bot shuru karo\n/stop - Bot band karo\nAap sidha message bhej kar bhi baat kar sakte ho.")

# /stop command
def stop(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id
    active_users[user_id] = False
    update.message.reply_text("🛑 Bot aapke liye band ho gaya hai.\n/start bhejkar wapas chalu kar sakte ho.")

# User messages handle
def chat_with_gpt(update: Update, context: CallbackContext) -> None:
    user_id = update.effective_user.id

    if not active_users.get(user_id, False):
        update.message.reply_text("❌ Aapne bot ko stop kar diya hai. /start bhejkar wapas chalu karo.")
        return

    user_message = update.message.text

    try:
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=user_message,
            max_tokens=200,
            temperature=0.7,
        )
        reply = response.choices[0].text.strip()
        update.message.reply_text(reply)
    except Exception as e:
        logger.error(e)
        update.message.reply_text("⚠️ Error aagaya, thoda baad try karo.")

# Main function
def main():
    updater = Updater(TELEGRAM_BOT_TOKEN, use_context=True)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("start", start))
    dispatcher.add_handler(CommandHandler("help", help_command))
    dispatcher.add_handler(CommandHandler("stop", stop))
    dispatcher.add_handler(MessageHandler(Filters.text & ~Filters.command, chat_with_gpt))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()