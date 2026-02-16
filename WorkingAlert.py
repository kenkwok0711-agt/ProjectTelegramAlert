import os
import time
from datetime import datetime
import schedule
from dotenv import load_dotenv
from telegram import Bot
from telegram.error import TelegramError

load_dotenv()

i=0

# Telegram 配置
TELEGRAM_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
    raise ValueError("請檢查 .env 檔案，缺少 TELEGRAM_BOT_TOKEN 或 TELEGRAM_CHAT_ID")

bot = Bot(token=TELEGRAM_TOKEN)


def send_alert():
    now = datetime.now()
    current_hour = now.hour
    current_minute = now.minute
    
    # 只在 06:00 ~ 18:00 之間，且分鐘是 58 分時才發送
    if 6 <= current_hour <= 18 and current_minute ==58:
        message = "夠鐘做野啦~ 🚀"
        try:
            bot.send_message(
                chat_id=TELEGRAM_CHAT_ID,
                text=message,
                parse_mode='Markdown'
            )
            print(f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] 已發送：{message}")
        except TelegramError as e:
            print(f"Telegram 發送失敗: {e}")

# 每分鐘檢查一次
schedule.every(1).minutes.do(send_alert)

print("Telegram 提醒程式已啟動...")
print("每天 06:00 ~ 18:00 的 XX:58 會發送「夠鐘做野啦~」")

# 主循環
while True:
    schedule.run_pending()
    time.sleep(15)
    print('current_minute = 'current_minute)
    