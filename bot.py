#!/usr/bin/env python3
"""Bot Factory — Remote Control for your server via Telegram"""

import logging
import subprocess
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, filters, ContextTypes

TOKEN = "8829071290:AAGrE1qMHBd_MspSubutU8qOg3DblvQPfzU"
ALLOWED_USERS = [5614508433]
TEMPLATES_DIR = os.path.join(os.path.dirname(__file__), "templates")
logging.basicConfig(level=logging.INFO)

TEMPLATES = {
    "barber": {"name": "💈 Barber Sweden", "desc": "بوت حلاقين مع أزرار، حجز، أسعار", "dir": "barber"},
    "empty": {"name": "📦 قالب فاضي", "desc": "ابدأ مشروعك من الصفر", "dir": "empty"}
}

def run_bash(cmd):
    try:
        r = subprocess.run(cmd, shell=True, capture_output=True, text=True, timeout=30)
        out = r.stdout.strip() + "\n" + r.stderr.strip()
        return out.strip() or "(فارغ)"
    except Exception as e:
        return f"❌ خطأ: {e}"

async def start(update, context):
    if update.effective_user.id not in ALLOWED_USERS:
        return await update.message.reply_text("⛔ غير مصرح")
    keyboard = [
        [InlineKeyboardButton("📊 حالة السيرفر", callback_data="status")],
        [InlineKeyboardButton("📦 القوالب", callback_data="templates")],
        [InlineKeyboardButton("🔄 تشغيل قالب", callback_data="run_barber")],
        [InlineKeyboardButton("📋 الأوامر", callback_data="help")]
    ]
    await update.message.reply_text(
        "🤖 **Bot Factory** — ريموت كنترول سيرفرك\n\nاكتب أمر أو استخدم الأزرار 👇",
        reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown"
    )

async def button_handler(update, context):
    q = update.callback_query
    await q.answer()
    d = q.data
    if d == "status":
        s = run_bash("uptime && echo '---' && free -h | head -3")
        await q.edit_message_text(f"📊 **حالة السيرفر**\n```\n{s}\n```", parse_mode="Markdown")
    elif d == "templates":
        txt = "📦 **القوالب المتاحة:**\n\n"
        for k, v in TEMPLATES.items():
            txt += f"• **{v['name']}**: {v['desc']}\n"
        txt += "\nاكتب `شغل [اسم القالب]`"
        await q.edit_message_text(txt, parse_mode="Markdown")
    elif d == "run_barber":
        await deploy_template("barber", q)
    elif d == "help":
        await q.edit_message_text(
            "📋 **الأوامر:**\n"
            "• `/start` — القائمة\n"
            "• `شغل [قالب]` — ينشئ بوت من قالب\n"
            "• `حالة` — حالة السيرفر\n"
            "• `أمر [bash]` — ينفذ أمر\n"
            "• `قوالب` — القوالب المتاحة", parse_mode="Markdown"
        )

async def deploy_template(name, reply_target):
    t = TEMPLATES.get(name)
    if not t:
        await reply_target.edit_message_text("❌ قالب غير موجود")
        return
    src = os.path.join(TEMPLATES_DIR, t["dir"])
    dst = f"/root/bots/{name}"
    cmds = f"mkdir -p /root/bots && cp -r {src} {dst} 2>/dev/null; cd {dst} 2>/dev/null && ls; echo '✅ تم النشر في {dst}'"
    out = run_bash(cmds)
    if hasattr(reply_target, 'edit_message_text'):
        await reply_target.edit_message_text(f"✅ **{t['name']}** منشور!\n```\n{out}\n```", parse_mode="Markdown")
    else:
        await reply_target.reply_text(f"✅ **{t['name']}** منشور!\n```\n{out}\n```", parse_mode="Markdown")

async def msg_handler(update, context):
    if update.effective_user.id not in ALLOWED_USERS:
        return
    text = update.message.text.strip()
    if text.startswith("شغل "):
        name = text[3:].strip()
        msg = await update.message.reply_text("⏳ جاري النشر...")
        await deploy_template(name.replace(" ", ""), msg)
    elif text in ("حالة", "status"):
        s = run_bash("uptime && echo '---' && free -h | head -3")
        await update.message.reply_text(f"📊 **حالة السيرفر**\n```\n{s}\n```", parse_mode="Markdown")
    elif text.startswith("أمر "):
        cmd = text[3:].strip()
        await update.message.reply_text(f"⚡ تشغيل: `{cmd}`", parse_mode="Markdown")
        out = run_bash(cmd)
        await update.message.reply_text(f"```\n{out[:3000]}\n```", parse_mode="Markdown")
    elif text in ("قوالب", "templates"):
        txt = "📦 **القوالب:**\n"
        for k, v in TEMPLATES.items():
            txt += f"• {v['name']} — `شغل {k}`\n"
        await update.message.reply_text(txt, parse_mode="Markdown")
    else:
        await update.message.reply_text("🤖 Bot Factory جاهز! استخدم `/start`")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, msg_handler))
    print("🤖 Bot Factory running...")
    app.run_polling()

if __name__ == "__main__":
    main()