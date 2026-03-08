#!/bin/bash
# Telegram Copilot Bot 一键部署脚本
# 在新环境中运行此脚本即可恢复完整环境

set -e

echo "=== Telegram Copilot Bot Setup ==="

# 检测系统
if command -v apt-get &> /dev/null; then
    PKG_MANAGER="apt-get"
elif command -v yum &> /dev/null; then
    PKG_MANAGER="yum"
else
    echo "Unsupported package manager"
    exit 1
fi

# 1. 安装系统依赖
echo "[1/5] Installing system dependencies..."
if [ "$PKG_MANAGER" = "apt-get" ]; then
    sudo apt-get update
    sudo apt-get install -y python3 python3-pip python3-venv wget unzip curl
elif [ "$PKG_MANAGER" = "yum" ]; then
    sudo yum install -y python3 python3-pip wget unzip curl
fi

# 2. 创建虚拟环境
echo "[2/5] Creating Python virtual environment..."
cd "$(dirname "$0")"
python3 -m venv venv
source venv/bin/activate

# 3. 安装 Python 依赖
echo "[3/5] Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# 4. 下载 Chrome 和 ChromeDriver
echo "[4/5] Downloading Chrome and ChromeDriver..."
BROWSER_DIR="$(pwd)/browser"
mkdir -p "$BROWSER_DIR"

# 下载 Chrome
if [ ! -f "$BROWSER_DIR/chrome.deb" ]; then
    echo "Downloading Chrome..."
    wget -q "https://dl.google.com/linux/direct/google-chrome-stable_current_amd64.deb" -O "$BROWSER_DIR/chrome.deb"
fi

# 解压 Chrome
if [ ! -d "$BROWSER_DIR/opt" ]; then
    echo "Extracting Chrome..."
    cd "$BROWSER_DIR"
    ar x chrome.deb
    tar -xf data.tar.xz
    cd - > /dev/null
fi

# 获取 Chrome 版本
CHROME_VERSION=$("$BROWSER_DIR/opt/google/chrome/chrome" --version 2>/dev/null | grep -oP '\d+\.\d+\.\d+\.\d+' | head -1)
echo "Chrome version: $CHROME_VERSION"

# 下载 ChromeDriver
if [ ! -f "$BROWSER_DIR/chromedriver-linux64/chromedriver" ]; then
    echo "Downloading ChromeDriver..."
    wget -q "https://storage.googleapis.com/chrome-for-testing-public/${CHROME_VERSION}/linux64/chromedriver-linux64.zip" -O "$BROWSER_DIR/chromedriver.zip"
    cd "$BROWSER_DIR"
    unzip -o chromedriver.zip
    cd - > /dev/null
fi

# 5. 验证安装
echo "[5/5] Verifying installation..."
python3 -c "
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service

options = Options()
options.add_argument('--headless=new')
options.add_argument('--no-sandbox')
options.add_argument('--disable-dev-shm-usage')
options.add_argument('--disable-gpu')
options.binary_location = '$BROWSER_DIR/opt/google/chrome/chrome'
service = Service('$BROWSER_DIR/chromedriver-linux64/chromedriver')
driver = webdriver.Chrome(service=service, options=options)
driver.get('https://www.google.com')
print('Chrome test passed! Title:', driver.title)
driver.quit()
"

echo ""
echo "=== Setup Complete! ==="
echo ""
echo "To start the bot:"
echo "  cd $(pwd)"
echo "  source venv/bin/activate"
echo "  python bot.py"
echo ""
echo "To run in background:"
echo "  nohup python bot.py > bot.log 2>&1 &"
