import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, ReplyKeyboardRemove

from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.memory import MemoryStorage

TOKEN = ""

bot = Bot(token=TOKEN)

storage = MemoryStorage()

dp = Dispatcher(storage=storage)

# состояния
class Registration(StatesGroup):
    waiting_for_name = State()
    waiting_for_race = State()


class DeleteRegistration(StatesGroup):
    waiting_for_delete_name = State()


# глав меню
main_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Записаться")],
        [KeyboardButton(text="Список участников")],
        [KeyboardButton(text="Удалить запись")]
    ],
)

# дистанция
race_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="5 км")],
        [KeyboardButton(text="10 км")],
        [KeyboardButton(text="21 км")],
        [KeyboardButton(text="42 км")]
    ],
)

@dp.message(Command("start"))
async def start_handler(message: Message):

    await message.answer(
        "Добро пожаловать в систему записи на марафон!\n\n"
        "Выберите действие:",
        reply_markup=main_keyboard
    )

@dp.message(lambda message: message.text == "Записаться")
async def registration_start(message: Message, state: FSMContext):

    await message.answer(
        "Введите ваше ФИО:",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(Registration.waiting_for_name)

@dp.message(Registration.waiting_for_name)
async def get_name(message: Message, state: FSMContext):

    await state.update_data(full_name=message.text)

    await message.answer(
        "Выберите тип забега:",
        reply_markup=race_keyboard
    )

    await state.set_state(Registration.waiting_for_race)

@dp.message(Registration.waiting_for_race)
async def get_race(message: Message, state: FSMContext):

    race_type = message.text

    user_data = await state.get_data()

    full_name = user_data["full_name"]

    with open("registrations.txt", "a", encoding="utf-8") as file:
        file.write(
            f"ФИО: {full_name} | Забег: {race_type}\n"
        )

    await message.answer(
        "Регистрация успешно завершена!\n\n"
        f"ФИО: {full_name}\n"
        f"Тип забега: {race_type}",
        reply_markup=main_keyboard
    )

    await state.clear()

@dp.message(lambda message: message.text == "Список участников")
async def show_list(message: Message):

    try:
        with open("registrations.txt", "r", encoding="utf-8") as file:
            data = file.read()

        if data.strip() == "":
            await message.answer(
                "Список участников пуст.",
                reply_markup=main_keyboard
            )
        else:
            await message.answer(
                "Список участников:\n\n" + data,
                reply_markup=main_keyboard
            )

    except FileNotFoundError:
        await message.answer(
            "Файл регистраций ещё не создан.",
            reply_markup=main_keyboard
        )

# удаление
@dp.message(lambda message: message.text == "Удалить запись")
async def delete_start(message: Message, state: FSMContext):

    await message.answer(
        "Введите ФИО участника для удаления:",
        reply_markup=ReplyKeyboardRemove()
    )

    await state.set_state(DeleteRegistration.waiting_for_delete_name)

@dp.message(DeleteRegistration.waiting_for_delete_name)
async def delete_registration(message: Message, state: FSMContext):

    delete_name = message.text

    try:
        with open("registrations.txt", "r", encoding="utf-8") as file:
            lines = file.readlines()

        found = False

        with open("registrations.txt", "w", encoding="utf-8") as file:

            for line in lines:

                if delete_name not in line:
                    file.write(line)
                else:
                    found = True

        if found:
            await message.answer(
                f"Запись участника\n\"{delete_name}\"\nуспешно удалена.",
                reply_markup=main_keyboard
            )
        else:
            await message.answer(
                "Участник не найден.",
                reply_markup=main_keyboard
            )

    except FileNotFoundError:
        await message.answer(
            "Файл регистраций не существует.",
            reply_markup=main_keyboard
        )

    await state.clear()

async def main():

    print("Бот запущен!")
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())