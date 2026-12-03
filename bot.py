import os
import random
import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# --- Text Content ---

WELCOME = (
    "Welcome to forex_BOT! 👋\n\n"
    "Learn forex, business & money basics the simple way.\n"
    "📈 Forex basics\n"
    "💡 Business concepts\n"
    "💰 Financial literacy\n\n"
    "Type /help to explore.\n\n"
    "⚠️ Educational content only — no financial advice or signals."
)

HELP = (
    "📚 *forex_BOT Menu*\n\n"
    "/start – Welcome message\n"
    "/help – Show this menu\n"
    "/forex – Currency market basics\n"
    "/business – Business concepts\n"
    "/literacy – Financial literacy tips\n"
    "/tip – Get a random educational tip\n\n"
    "⚠️ Educational content only — no financial advice or signals."
)

FOREX = (
    "📈 *Forex Basics*\n\n"
    "Forex is the market where currencies are traded.\n"
    "• Prices move based on supply & demand.\n"
    "• Currencies are quoted in pairs (e.g., EUR/USD).\n"
    "• Always learn risk management first.\n\n"
    "⚠️ Educational content only."
)

BUSINESS = (
    "💡 *Business Concepts*\n\n"
    "• Start small, validate ideas early.\n"
    "• Track income vs. expenses.\n"
    "• Reinvest profits into growth.\n"
    "• Understand your target audience.\n\n"
    "⚠️ Educational content only."
)

LITERACY = (
    "💰 *Financial Literacy*\n\n"
    "• Save before you spend.\n"
    "• Avoid debt for non-essentials.\n"
    "• Build an emergency fund.\n"
    "• Understand risk before investing.\n\n"
    "⚠️ Educational content only."
)

# List of simple tips to randomly select from
TIPS = [
    "📈 *Tip:* Never risk more than 1-2% of your capital on a single trade.",
    "💡 *Tip:* A simple business idea validated by 10 real customers is better than a complex idea with none.",
    "💰 *Tip:* Pay yourself first. Set aside savings the moment you get paid.",
    "📈 *Tip:* Emotions are the enemy of trading. Stick to a plan.",
    "💡 *Tip:* Keep your personal finances separate from your business finances.",
    "💰 *Tip:* An emergency fund should cover 3-6 months of living expenses."
]

# --- Command Handlers ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(WELCOME)

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(HELP, parse_mode="Markdown")

async def forex(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(FOREX, parse_mode="Markdown")

async def business(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(BUSINESS, parse_mode="Markdown")

async def literacy(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(LITERACY, parse_mode="Markdown")

async def tip(update: Update, context: ContextTypes.DEFAULT_TYPE):
    # Select a random tip and send it
    random_tip = random.choice(TIPS)
    await update.message.reply_text(random_tip, parse_mode="Markdown")

# --- Main Application ---

def main():
    token = os.environ.get("BOT_TOKEN")
    if not token:
        raise ValueError("BOT_TOKEN environment variable not set")
    
    app = ApplicationBuilder().token(token).build()
    
    # Add handlers
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("forex", forex))
    app.add_handler(CommandHandler("business", business))
    app.add_handler(CommandHandler("literacy", literacy))
    app.add_handler(CommandHandler("tip", tip))
    
    logging.info("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
