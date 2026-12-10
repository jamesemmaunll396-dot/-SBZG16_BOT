from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN")

# Text message with the FIRST link at the top
WELCOME_TEXT = """🔔បើកអាខោនឥឡូវនេះ ថែមជូន100% ភ្លាមៗ!

🔗បង្កើតអាខោន: https://t.me/SB24PT88B8168"""

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # ONE press option under the message for the SECOND link
    keyboard = [
        [InlineKeyboardButton("👉 ចុចទីនេះដើម្បីបង្កើតអាខោន (លីង 2)", url="https://t.me/SB24PT88B8169")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Send the message with the button attached
    await update.message.reply_text(
        WELCOME_TEXT,
        reply_markup=reply_markup,
        disable_web_page_preview=True # Keeps the message clean so the link doesn't make a huge box
    )

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    
    # Start polling
    app.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
