# Telegram Copilot Bot 状态文件
# 此文件记录 Bot 运行状态，用于恢复

## 最后更新
- 时间: 2025-03-08
- 状态: 运行中

## Bot 信息
- Bot Token: 8533918353:AAG6Pxr0A4C4kJpCVjYzbtwtFzN4KZCcRag
- Bot Username: @Myxiaomiopbot
- GitHub 用户: ctz168

## 依赖版本
- Python: 3.12
- pyTelegramBotAPI: 4.14.0
- selenium: 4.18.1
- Chrome: 145.0.7632.159

## 快速恢复命令

### 方式1: 全新环境
```bash
git clone <你的仓库地址>
cd tc
chmod +x setup.sh
./setup.sh
./start.sh
```

### 方式2: 已配置环境
```bash
cd tc
./start.sh
```

### 方式3: 手动启动
```bash
cd tc
source venv/bin/activate
python -c "import telebot; telebot.TeleBot('8533918353:AAG6Pxr0A4C4kJpCVjYzbtwtFzN4KZCcRag').delete_webhook()"
nohup python bot.py > bot.log 2>&1 &
```

## 注意事项
1. 首次运行需要输入 GitHub 设备验证码
2. 验证码会发送到 Telegram
3. 在 Telegram 中回复验证码即可完成验证
