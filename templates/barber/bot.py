#!/usr/bin/env python3
"""💈 Barber Sweden Bot — قالب جاهز"""
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "8829071290:AAGrE1qMHBd_MspSubutU8qOg3DblvQPfzU"
logging.basicConfig(level=logging.INFO)

SERVICES = {
    "klippning": "✂️ Klippning — 300 kr",
    "skagg": "🧔 Skäggtrim — 150 kr",
    "bada": "💈 Klippning+Skägg — 400 kr",
    "barn": "👦 Barn (under 12) — 200 kr"
}

async def start(update, context):
    keyboard = [
        [InlineKeyboardButton("💇 Priser", callback_data="priser")],
        [InlineKeyboardButton("📅 Boka tid", callback_data="boka")],
        [InlineKeyboardButton("🛍️ Produkter", callback_data="produkter")]
    ]
    await update.message.reply_text(
        "🇸🇪 **Barber Sweden** ✂️\n\nVälkommen! Tryck på knapparna 👇",
        reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown"
    )

async def button_handler(update, context):
    q = update.callback_query
    await q.answer()
    d = q.data
    if d == "priser":
        await q.edit_message_text("💈 **Priser**\n\n" + "\n".join(SERVICES.values()) + "\n\n💳 Swish", parse_mode="Markdown")
    elif d == "boka":
        await q.edit_message_text("📅 Skriv datum: `2026-05-20`\n\nExempel: `boka 2026-05-20 14:00`", parse_mode="Markdown")
    elif d == "produkter":
        await q.edit_message_text("🛍️ **Produkter**\n\n• Schampo — 199 kr\n• Hårvax — 149 kr\n• Skäggolja — 179 kr\n• Kit (allt) — 299 kr", parse_mode="Markdown")

async def msg_handler(update, context):
    t = update.message.text.lower()
    if "boka" in t:
        await update.message.reply_text("✅ Din bokning är mottagen! Vi kontaktar dig snart.")
    else:
        await update.message.reply_text("🇸🇪 Barber Sweden — använd /start för meny")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, msg_handler))
    print("💈 Barber Sweden bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()