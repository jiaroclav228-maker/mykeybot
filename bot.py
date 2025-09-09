from aiogram import Bot, Dispatcher, executor, types
import asyncio

from keyboards.reply import reply_keyboard
from keyboards.inline import inline_keyboard
from keyboards.remove import remove_keyboard

API_TOKEN = "8161623143:AAHnWdKR_lWNcqv-M_y3TEELZhq1hw-tU9k"

loop = asyncio.get_event_loop()
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot, loop=loop)


@dp.message_handler(commands=["start"])
async def start(message: types.Message):
    await message.answer(
        "Привіт! Обери варіант:",
        reply_markup=reply_keyboard
    )


@dp.message_handler(lambda m: m.text == "Inline меню")
async def show_inline(message: types.Message):
    await message.answer(
        "Ось інлайн-клавіатура:",
        reply_markup=inline_keyboard
    )


@dp.message_handler(lambda m: m.text == "Прибрати клавіатуру")
async def remove(message: types.Message):
    await message.answer(
        "Клавіатура прибрана",
        reply_markup=remove_keyboard
    )
    
@dp.callback_query_handler(lambda c: c.data == "btn_1")
async def callback_btn1(callback: types.CallbackQuery):
    await callback.answer("Натиснув першу кнопку!")
    await callback.message.answer("Ти обрав кнопку 1 ✅")


@dp.callback_query_handler(lambda c: c.data == "btn_2")
async def callback_btn2(callback: types.CallbackQuery):
    await callback.answer("Натиснув другу кнопку!")
    await callback.message.answer("Ти обрав кнопку 2 ✅")


if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)