import asyncio

from aiogram.client.default import DefaultBotProperties

from config import settings
from models import vacancy

from aiogram import Bot, Dispatcher, F
from aiogram.enums import ParseMode
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message, InlineKeyboardButton, CallbackQuery
from aiogram.utils.keyboard import ReplyKeyboardBuilder, InlineKeyboardBuilder

from models.vacancy import Category, Vacancy

TOKEN = '5642718560:AAGGhO5zuSFO6qvQwUAO9410o216PGCFm7A'

dp = Dispatcher()


class NewCategory(StatesGroup):
    name = State()


class NewVacancy(StatesGroup):
    category_id = State()
    name = State()
    salary = State()


def make_category_inline_btns():
    categories = Category.get_all()
    ikm = InlineKeyboardBuilder()
    for category in categories:
        ikm.row(
            InlineKeyboardButton(text=category.name, callback_data=f'category:{category.id}'),
        )
    return ikm


def make_vacancy_inline_btns():
    vacancies = Vacancy.get_all()
    ikm = InlineKeyboardBuilder()
    for _vacancy in vacancies:
        ikm.row(
            InlineKeyboardButton(text=vacancy.name, callback_data=f'vacancy:{_vacancy.id}'),
        )
    return ikm


@dp.message(CommandStart())
async def command_start(message: Message) -> None:
    await message.answer('Xush kelibsiz')


@dp.message(Command("add_category"))
async def add_category(message: Message, state: FSMContext) -> None:
    await message.answer('Kategoriya nomini kiriting')
    await state.set_state(NewCategory.name)


@dp.message(NewCategory.name)
async def callback_handler(message: Message, state: FSMContext) -> None:
    new_category = message.text
    Category.create(name=new_category)
    await state.clear()
    await message.answer('Category muvaffaqiyatli qo`shildi')


@dp.message(Command("add_vacancy"))
async def add_vacancy(message: Message) -> None:
    await message.answer('Categoryni tanlang')
    ikm = make_category_inline_btns()
    await message.answer('Categoriylar', reply_markup=ikm.as_markup())


@dp.callback_query(F.data.startswith('category:'))
async def callback_handler(callback: CallbackQuery, state: FSMContext) -> None:
    category_id = callback.data.removeprefix('category:')
    await state.update_data(category_id=category_id)
    await state.set_state(NewVacancy.name)
    await callback.message.answer('Vacancy nomini kiriting')


@dp.message(NewVacancy.name)
async def callback_handler(message: Message, state: FSMContext) -> None:
    new_vacancy = message.text
    await state.update_data(name=new_vacancy)
    await state.set_state(NewVacancy.salary)
    await message.answer('Maoshni kiriting (minimal 500 000)')


@dp.message(NewVacancy.salary)
async def callback_handler(message: Message, state: FSMContext) -> None:
    salary = message.text
    if int(salary) < 500_000:
        await message.answer('Salary 500_000 dan katta bo`lishi kerak')
        return
    else:
        await state.update_data(salary=salary)
        data = await state.get_data()
        Vacancy.create(name=data['name'], salary=data['salary'], category_id=data['category_id'])
        await state.clear()
        await message.answer('Vacancy muvaffaqiyatli qo`shildi')


async def main() -> None:
    bot = Bot(settings.TELEGRAM_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
