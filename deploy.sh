#!/bin/bash
# Bot Factory — أمر تشغيل واحد
set -e
echo "🤖 Bot Factory — تركيب..."
pip3 install python-telegram-bot requests 2>/dev/null || pip install python-telegram-bot requests 2>/dev/null
cd "$(dirname "$0")"
nohup python3 bot.py > /var/log/bot-factory.log 2>&1 &
echo "✅ Bot Factory شغال!"
echo "📋 السجل: tail -f /var/log/bot-factory.log"