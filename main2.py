from datetime import datetime
import random

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router = Router()


@router.message(Command("time"))
async def cmd_time(message: Message):
    now = datetime.now().strftime("%d.%m.%Y %H:%M")
    await message.answer(f"Сейчас: {now}")


@router.message(Command("random"))
async def cmd_random(message: Message):
    number = random.randint(1, 100)
    await message.answer(f"Твоё случайное число: {number}")