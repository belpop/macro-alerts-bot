import asyncio
from sources.rss import fetch_news
from notify.telegram import send_telegram

async def run_scheduler():
    while True:
        news = fetch_news()
        for item in news:
            if item["score"] >= 60:
                await send_telegram(f"[ALERT] {item['title']}\n{item['link']}")
        await asyncio.sleep(60)
