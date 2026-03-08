#!/usr/bin/env python3

import telebot
import os
import sys
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 如果你希望固定使用某个 BOT_TOKEN，请直接填在这里；也可通过环境变量覆盖
BOT_TOKEN = os.getenv('BOT_TOKEN', '8533918353:AAG6Pxr0A4C4kJpCVjYzbtwtFzN4KZCcRag')

# 你的 Codespace URL；也可通过环境变量覆盖
CODESPACE_URL = os.getenv('CODESPACE_URL', 'https://super-eureka-rj4xj4rxjwph544q.github.dev/')  # 设置为你的GitHub Codespace URL

if not BOT_TOKEN or not CODESPACE_URL:
    print("请设置 BOT_TOKEN 和 CODESPACE_URL（可通过环境变量或在脚本里填写）")
    exit(1)

driver = None  # 全局driver变量

def is_driver_alive():
    try:
        driver.current_url
        return True
    except:
        return False

def init_driver():
    global driver
    try:
        if driver:
            driver.quit()
    except:
        pass
    options = Options()
    options.add_argument('--headless=new')
    options.add_argument('--no-sandbox')
    options.add_argument('--disable-dev-shm-usage')
    options.add_argument('--disable-gpu')
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-software-rasterizer')
    options.add_argument('--disable-setuid-sandbox')
    options.add_argument('--hide-scrollbars')
    options.add_argument('--window-size=1920,1080')
    # 使用本地安装的 Chrome 和 chromedriver
    options.binary_location = '/home/z/my-project/tc/browser/opt/google/chrome/chrome'
    service = Service('/home/z/my-project/tc/browser/chromedriver-linux64/chromedriver')
    driver = webdriver.Chrome(service=service, options=options)
    driver.get(CODESPACE_URL)
    time.sleep(10)
    driver.save_screenshot('page_loaded.png')
    print("Driver initialized")

    # 如果是登录页面，自动登录
    if 'login' in driver.current_url or 'Sign in' in driver.title:
        print("Detected login page, attempting to log in...")
        try:
            # 等待用户名字段
            username_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, 'login_field'))
            )
            username_field.send_keys('ctz168')
            
            # 密码字段
            password_field = driver.find_element(By.ID, 'password')
            password_field.send_keys('Dongshan@168')
            
            # 点击登录按钮
            login_button = driver.find_element(By.NAME, 'commit')
            login_button.click()
            
            # 等待登录完成，可能有2FA或其他
            time.sleep(10)
            print(f"After login: {driver.title}")
            print(f"URL: {driver.current_url}")
            driver.save_screenshot('after_login.png')
            
        except Exception as e:
            print(f"Login failed: {e}")

    # 尝试打开Copilot Chat
    try:
        actions = ActionChains(driver)
        actions.key_down(Keys.CONTROL).key_down(Keys.ALT).send_keys('i').key_up(Keys.ALT).key_up(Keys.CONTROL).perform()
        time.sleep(5)  # 等待Copilot打开
        driver.save_screenshot('after_copilot.png')
        print("Screenshot after opening Copilot: after_copilot.png")
    except Exception as e:
        print(f"Failed to open Copilot: {e}")

# 初始化driver
init_driver()

# 假设Copilot输入框的selector（需要根据实际页面调整）
input_selector = 'textarea'  # 更通用的selector
output_selector = '.copilot-response'  # 示例，需要检查

wait = WebDriverWait(driver, 20)

if len(sys.argv) > 1 and sys.argv[1] == 'test':
    print("Test mode, skipping bot init")
    bot = None
else:
    bot = telebot.TeleBot(BOT_TOKEN)

is_waiting_code = False

if bot:
    try:
        me = bot.get_me()
        print(f"Bot connected: @{me.username}")
    except Exception as e:
        print(f"Bot token invalid: {e}")
        exit(1)
    print("Bot started in polling mode...")

def handle_message(message):
    global is_waiting_code
    print(f"Received message: {message.text}")
    if not is_driver_alive():
        print("Driver not alive, reinitializing...")
        init_driver()
    
    if is_waiting_code:
        # 输入验证码
        if not is_driver_alive():
            print("Driver not alive during code input, reinitializing...")
            init_driver()
            if bot:
                bot.reply_to(message, "会话已重置，请重新输入验证码")
            return
        try:
            code_field = WebDriverWait(driver, 10).until(
                EC.presence_of_element_located((By.ID, 'otp'))
            )
            code_field.clear()
            code_field.send_keys(message.text)
            time.sleep(1)
            # 尝试多种方式提交
            submitted = False
            # 方式1: 按 Enter 键
            try:
                code_field.send_keys(Keys.RETURN)
                submitted = True
                print("Submitted via Enter key")
            except:
                pass
            # 方式2: 尝试点击提交按钮
            if not submitted:
                try:
                    submit_button = driver.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
                    submit_button.click()
                    submitted = True
                    print("Submitted via submit button")
                except:
                    pass
            # 方式3: 查找任何包含验证文本的按钮
            if not submitted:
                try:
                    submit_button = driver.find_element(By.XPATH, "//button[contains(text(),'Verify') or contains(text(),'verify') or contains(text(),'Continue') or contains(text(),'continue') or contains(text(),'Submit')]")
                    submit_button.click()
                    submitted = True
                    print("Submitted via text button")
                except:
                    pass
            # 方式4: 查找 input submit
            if not submitted:
                try:
                    submit_button = driver.find_element(By.XPATH, "//input[@type='submit']")
                    submit_button.click()
                    submitted = True
                    print("Submitted via input submit")
                except:
                    pass
            time.sleep(5)
            print(f"After code input: {driver.title}")
            print(f"URL: {driver.current_url}")
            driver.save_screenshot('after_code_input.png')
            is_waiting_code = False
            if bot:
                bot.reply_to(message, "验证码已输入，请稍后测试")
        except Exception as e:
            print(f"Code input failed: {e}")
            if "invalid session id" in str(e).lower() or "disconnected" in str(e).lower():
                print("Session error during code input, reinitializing driver...")
                init_driver()
                if bot:
                    bot.reply_to(message, "会话已重置，请重新输入验证码")
            else:
                if bot:
                    bot.reply_to(message, f"输入失败: {str(e)}")
    else:
        # 检查是否需要验证码
        try:
            current_url = driver.current_url
            if 'verified-device' in current_url:
                if bot:
                    bot.reply_to(message, "需要GitHub设备验证，请回复6位验证码")
                is_waiting_code = True
                return
        except Exception as e:
            print(f"Error checking URL: {e}")
            if "invalid session id" in str(e).lower() or "disconnected" in str(e).lower():
                print("Session error during URL check, reinitializing driver...")
                init_driver()
                if bot:
                    bot.reply_to(message, "会话已重置，请重试")
                return
            else:
                if bot:
                    bot.reply_to(message, f"错误: {str(e)}")
                return
        
        # 正常处理
        if not is_driver_alive():
            print("Driver not alive during normal processing, reinitializing...")
            init_driver()
            if bot:
                bot.reply_to(message, "会话已重置，请重试")
            return
        try:
            # 保存当前页面截图
            driver.save_screenshot('debug_page.png')
            print("Saved debug screenshot")
            
            # 尝试多种方式找到 Copilot 输入框
            input_box = None
            
            # 方式1: 查找 contenteditable div (Copilot 常用)
            try:
                input_box = driver.find_element(By.CSS_SELECTOR, 'div[contenteditable="true"]')
                print("Found contenteditable div")
            except:
                pass
            
            # 方式2: 查找 Copilot 特定的输入框
            if not input_box:
                try:
                    input_box = driver.find_element(By.CSS_SELECTOR, '.chat-input, .copilot-input, [data-testid="chat-input"]')
                    print("Found copilot specific input")
                except:
                    pass
            
            # 方式3: 查找包含 placeholder 的元素
            if not input_box:
                try:
                    input_box = driver.find_element(By.XPATH, '//div[contains(@placeholder, "Describe") or contains(@placeholder, "Ask") or contains(@placeholder, "Type")]')
                    print("Found input by placeholder")
                except:
                    pass
            
            # 方式4: 查找 textarea (排除终端的)
            if not input_box:
                try:
                    textareas = driver.find_elements(By.TAG_NAME, 'textarea')
                    print(f"Found {len(textareas)} textareas")
                    for ta in textareas:
                        class_name = ta.get_attribute('class') or ''
                        # 排除终端的 textarea
                        if 'xterm' not in class_name and 'ime-' not in class_name:
                            input_box = ta
                            print(f"Found non-terminal textarea: {class_name}")
                            break
                except:
                    pass
            
            # 方式5: 查找 input type text
            if not input_box:
                try:
                    input_box = driver.find_element(By.CSS_SELECTOR, 'input[type="text"]:not([class*="xterm"])')
                    print("Found text input")
                except:
                    pass
            
            if not input_box:
                if bot:
                    bot.reply_to(message, "未找到 Copilot 输入框，请稍后重试")
                return
            
            print(f"Using input element: {input_box.get_attribute('outerHTML')[:200]}")
            
            # 点击输入框获取焦点
            try:
                input_box.click()
                time.sleep(0.5)
            except:
                pass
            
            # 清空并输入消息
            input_box.clear()
            time.sleep(0.3)
            input_box.send_keys(message.text)
            time.sleep(0.5)
            
            # 提交（按 Enter）
            input_box.send_keys(Keys.RETURN)
            print("Message sent, waiting for response...")
            
            # 等待输出
            time.sleep(15)
            # 找到输出元素（需要调整selector）
            output_elements = driver.find_elements(By.CSS_SELECTOR, output_selector)
            if output_elements:
                output = output_elements[-1].text  # 取最新
            else:
                output = "未找到输出"
            print(f"Sending reply: {output}")
            if bot:
                bot.reply_to(message, output)
        except Exception as e:
            print(f"Error in normal processing: {str(e)}")
            if "invalid session id" in str(e).lower() or "disconnected" in str(e).lower():
                print("Session error detected, reinitializing driver...")
                init_driver()
                if bot:
                    bot.reply_to(message, "会话已重置，请重试")
            else:
                if bot:
                    bot.reply_to(message, f"错误: {str(e)}")

if bot:
    @bot.message_handler(func=lambda message: True)
    def telegram_handle_message(message):
        handle_message(message)

if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'test':
        print("Running test mode...")
        # 模拟消息处理
        class MockMessage:
            def __init__(self, text):
                self.text = text
        
        class MockBot:
            def reply_to(self, message, text):
                print(f"Reply: {text}")
        
        bot = MockBot()
        handle_message(MockMessage("Hello"))
        print("Test completed")
    else:
        # 使用 polling 模式
        print("Starting bot in polling mode...")
        print("Waiting for Telegram messages...")
        bot.infinity_polling()