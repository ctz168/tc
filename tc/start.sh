#!/bin/bash
# 快速启动脚本 - 用于已配置好的环境

cd "$(dirname "$0")"

# 检查虚拟环境
if [ ! -d "venv" ]; then
    echo "Virtual environment not found, running setup.sh..."
    ./setup.sh
fi

# 激活虚拟环境
source venv/bin/activate

# 删除 Telegram webhook（避免冲突）
python3 -c "
import telebot
try:
    bot = telebot.TeleBot('8533918353:AAG6Pxr0A4C4kJpCVjYzbtwtFzN4KZCcRag')
    bot.delete_webhook()
    print('Webhook cleared')
except Exception as e:
    print(f'Note: {e}')
"

# 杀死旧进程
pkill -f "bot.py" 2>/dev/null || true
pkill -f "chromedriver" 2>/dev/null || true
pkill -f "chrome" 2>/dev/null || true
sleep 2

# 启动 bot
echo "Starting Telegram Copilot Bot..."
nohup python bot.py > bot.log 2>&1 &

sleep 5
echo ""
echo "Bot started! Check logs with: tail -f bot.log"
echo "Current status:"
tail -5 bot.log
