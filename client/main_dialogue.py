from aiogram import Router, F
from aiogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.filters import Command
import httpx
import logging


client_route = Router()


start_window = InlineKeyboardMarkup(inline_keyboard=
                                    [InlineKeyboardButton(text="Профиль", callback_data="profile"), 
                                    InlineKeyboardButton(text="Модели", callback_data="models")])


@client_route.message(Command("start"))
async def start_command(message: Message):
    async with httpx.AsyncClient() as client:
        response = await client.post(url="https://API_of_models/create_user_account", json={"user_id": message.from_user.id})
    await message.answer("Добро пожаловать к нам в бот!")
    await message.answer("Этот бот позволяет общаться с различными AI моделями. В этом разделе можете посмотреть профиль либо можете перейти к своим диалогам с моделями.", reply_markup=start_window)
    logging.info(f" [!] User {message.from_user.id} started the bot.")

@client_route.message(F.data == "profile")
async def profile_button(message: Message):
    await message.answer("Здесь будет ваш профиль. В разработке.")
    logging.info(f" [!] User {message.from_user.id} clicked on Profile button.")

@client_route.message(F.data == "models")
async def models_button(message: Message):
    await message.answer("Здесь будут ваши модели. В разработке.")
    logging.info(f" [!] User {message.from_user.id} clicked on Models button.")