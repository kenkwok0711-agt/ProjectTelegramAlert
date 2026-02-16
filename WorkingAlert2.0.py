import os
import asyncio
import time
from datetime import datetime
import schedule
from dotenv import load_dotenv
from telegram import Bot
from telegram.constants import ParseMode
from telegram.error import TelegramError

load_dotenv()

# Telegram 配置
TELEGRAM_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')

if not TELEGRAM_TOKEN or not TELEGRAM_CHAT_ID:
    raise ValueError("請檢查 .env 檔案，缺少 TELEGRAM_BOT_TOKEN 或 TELEGRAM_CHAT_ID")

bot = Bot(token=TELEGRAM_TOKEN)


async def send_alert():
    now = datetime.now()
    current_hour = now.hour
    current_minute = now.minute
    
    # 只在 06:00 ~ 18:00 之間，且分鐘是 58 分時才發送
    if 6 <= current_hour <= 18 and current_minute == 58:
        message = "夠鐘做野啦~ 🚀"
        try:
            await bot.send_message(                    # ← 這裡一定要加 await
                chat_id=TELEGRAM_CHAT_ID,
                text=message,
                parse_mode=ParseMode.MARKDOWN_V2       # 改用更穩定的 MARKDOWN_V2
            )
            print(f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] 已發送：{message}")
        except TelegramError as e:
            print(f"Telegram 發送失敗: {e}")
        except Exception as e:
            print(f"其他錯誤: {e}")


async def main():
    print("Telegram 提醒程式已啟動...")
    print("每天 06:00 ~ 18:00 的 XX:58 會發送「夠鐘做野啦~ 🚀」")
    print("按 Ctrl + C 可安全停止程式\n")

    # 每分鐘檢查一次
    schedule.every(1).minutes.do(lambda: asyncio.create_task(send_alert()))

    while True:
        schedule.run_pending()
        await asyncio.sleep(15)                     # 用 asyncio.sleep 避免阻塞
        
        # 方便你在終端機看到目前時間（debug 用）
        now = datetime.now()
        print(f"目前時間: {now.strftime('%Y-%m-%d %H:%M:%S')}   "
              f"hour={now.hour:02d}, minute={now.minute:02d}")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n收到 Ctrl+C，程式已安全結束～")
    except Exception as e:
        print(f"程式發生錯誤: {e}")