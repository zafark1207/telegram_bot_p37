import asyncio
from os import getenv
from pyexpat.errors import messages
from datetime import datetime

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, ReplyKeyboardRemove, InputFile, FSInputFile, URLInputFile, LabeledPrice, InputMedia, \
    InputMediaPhoto, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

TOKEN = '5642718560:AAGGhO5zuSFO6qvQwUAO9410o216PGCFm7A'

dp = Dispatcher()


class Form(StatesGroup):
    name = State()
    birthdate = State()
    image = State()


@dp.message(CommandStart())
async def command_start(message: Message, state: FSMContext) -> None:
    await state.set_state(Form.name)
    await message.answer('Xush kelibsiz')
    await message.answer('Ismingizni kiriting')


@dp.message(Form.name)
async def function(message: Message, state: FSMContext) -> None:
    name = message.text
    if name.isdigit():
        await message.answer("Ism faqat xarflardan iborat bo`lishi kerak")
        return
    else:
        await state.update_data(name=name.capitalize())
        await state.set_state(Form.birthdate)
        await message.answer("Tug'ilgan yilingiz va sanani kiriting (yil.oy.kun)")


@dp.message(Form.birthdate)
async def function(message: Message, state: FSMContext) -> None:
    try:
        birthday = datetime.strptime(message.text, '%Y.%m.%d')
        age = datetime.now().year - birthday.year
        if age < 18:
            await message.answer("18 yoshdan katta bo`lish shart")
        await state.update_data(age=age, birthdate=birthday.date())
        await state.set_state(Form.image)
        await message.answer("Rasmingizni jo`nating")
    except Exception as e:
        await message.answer("Tug'ilgan yilingiz va sanani kiriting")


@dp.message(Form.image)
async def function(message: Message, state: FSMContext) -> None:
    if message.photo is None:
        await message.reply('Rasmingizni jo`nating (rasm formatda kelsin)')
        return
    file_id = message.photo[-1].file_id
    await state.update_data(image=file_id)
    data = await state.get_data()
    text = (f"<b>Ism:</b> {data['name']}\n"
            f"<b>Tug'ilgan sana</b> {data['birthdate']}\n"
            f"<b>Yoshi:</b> {data['age']}\n"
            f"<b>Telegram Id:</b> {message.from_user.id}\n")
    await message.answer_photo(data['image'], caption=text, parse_mode=ParseMode.HTML)


async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
