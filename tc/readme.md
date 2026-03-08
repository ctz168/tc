# tc

这是一个脚本，使用Selenium控制浏览器，将Telegram消息输入到GitHub Codespace的Copilot聊天框，并将输出返回给Telegram。

## 设置

1. 在Telegram中创建机器人并获取BOT_TOKEN（与@BotFather对话）。

2. 获取你的GitHub Codespace URL（例如：https://github.dev/...）。

3. 在Codespace中设置环境变量：
   - `export BOT_TOKEN=你的机器人令牌`
   - `export CODESPACE_URL=你的Codespace URL`

4. 安装依赖：
   - `pip install -r requirements.txt`
   - 浏览器已安装（Chromium）

5. 运行脚本：
   - `python bot.py`

## 注意

- 脚本假设无头模式运行，需要手动调整selector以匹配Copilot的输入和输出元素。
- 可能需要处理登录GitHub Codespace。
- 这是一个基本实现，可能需要调试和调整。

## 使用

- 在Telegram中向机器人发送消息，消息将被输入到Copilot。
- 机器人将回复Copilot的输出。