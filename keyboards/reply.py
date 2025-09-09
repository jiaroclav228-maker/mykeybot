from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

reply_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text="Inline меню"),
            KeyboardButton(text="Прибрати клавіатуру")
        ],
        [
            KeyboardButton(text="Просто кнопка")
        ]
    ],
    resize_keyboard=True
)