import asyncio
import csv
import json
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

# class Form(StatesGroup):
#     name = State()
#     birthdate = State()
#     image = State()

districts_csv = "districts.csv"
regions_csv = "regions.csv"
districts_json = "districts.json"
regions_json = "regions.json"


# with open(districts_csv, encoding='utf-8-sig') as csvfile:
#     reader = csv.DictReader(csvfile)
#     rows = list(reader)
#
# with open(districts_json, 'w', encoding='utf-8-sig') as jsonfile:
#     json.dump(rows, jsonfile, indent=4, ensure_ascii=False)
#
# with open(regions_csv, newline='', encoding='utf-8-sig') as csvfile:
#     reader = csv.DictReader(csvfile)
#     rows = list(reader)
#
# with open(regions_json, 'w', encoding='utf-8-sig') as jsonfile:
#     json.dump(rows, jsonfile, indent=4, ensure_ascii=False)


@dp.message(CommandStart())
async def command_start(message: Message) -> None:
    ikm = InlineKeyboardBuilder()
    with open('regions.json', 'r', encoding='utf-8-sig') as f:
        text = json.load(f)
        for region in text:
            ikm.add(InlineKeyboardButton(text=region['name'], callback_data=region['id']))
    ikm.adjust(1)
    await message.answer('Xush kelibsiz')
    await message.answer('Viloyatlar', reply_markup=ikm.as_markup())


@dp.callback_query()
async def callback_query(query: CallbackQuery) -> None:
    region_id = query.data
    await query.answer()

    with open('districts.json', 'r', encoding='utf-8-sig') as f:
        districts = json.load(f)

    ikm = InlineKeyboardBuilder()

    for district in districts:
        if district['region'] == region_id:
            ikm.add(
                InlineKeyboardButton(
                    text=district['name'],
                    callback_data=district['id']
                )
            )

    ikm.adjust(1)

    await query.message.edit_text(
        "Tumanlar:",
        reply_markup=ikm.as_markup()
    )


async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
