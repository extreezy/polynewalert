# Простой HTTP сервер для здоровья приложения (требуется для Koyeb)
from flask import Flask
import threading
import asyncio
from bot import PolymarketBot

app = Flask(__name__)

@app.route('/')
def health_check():
    return {'status': 'ok', 'service': 'polymarket-twitter-bot'}

def run_bot():
    """Запустить бота в отдельном потоке"""
    bot = PolymarketBot()
    asyncio.run(bot.check_new_markets())
    bot.run_scheduler()

if __name__ == '__main__':
    # Запускаем бота в фоновом потоке
    bot_thread = threading.Thread(target=run_bot, daemon=True)
    bot_thread.start()
    
    # Запускаем Flask сервер
    app.run(host='0.0.0.0', port=8080)