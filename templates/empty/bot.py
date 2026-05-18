#!/usr/bin/env python3
"""📦 قالب فاضي — ابدأ مشروعك من الصفر"""
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, filters, ContextTypes

TOKEN = "YOUR_BOT_TOKEN_HERE"
logging.basicConfig(level=logging.INFO)

async def start(update, context):
    keyboard = [[InlineKeyboardButton("🔧 قريباً", callback_data="soon")]]
    await update.message.reply_text(
        "👋 مرحباً! البوت قيد التطوير 🚀",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )

async def button_handler(update, context):
    q = update.callback_query
    await q.answer()
    await q.edit_message_text("🔧 قريباً...")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("📦 Empty bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()