from aiogram import Bot
from aiogram import Dispatcher
import main_dialogue
import admin_panel
import client_profile
from dotenv import load_dotenv
import os
from aiogram.fsm.storage.memory import MemoryStorage
import asyncio
import httpx


async def start_bot():
    load_dotenv()
    bot = Bot(token=os.getenv('BOT_TOKEN'))
    dp = Dispatcher(storage=MemoryStorage())
    dp.include_router(admin_panel.admin_route)
    dp.include_router(main_dialogue.client_route)
    dp.include_router(client_profile.client_profile_route)

    with httpx.AsyncClient() as client:
        resp = client.get()
        print(resp.json())

    await dp.start_polling(bot)



if __name__ == '__main__':
    asyncio.run(start_bot())
