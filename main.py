from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

TOKEN = "8755354406:AAHOr4gmz4vN-gMtdf959mAQhjQXlxenZgw"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("رباتت فعاله 😎")

app = Application.builder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))

app.run_polling()
