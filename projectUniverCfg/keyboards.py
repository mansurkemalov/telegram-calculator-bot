from telebot import types


def main_keyboard():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)

    keyboard.add(
        types.KeyboardButton("+"),
        types.KeyboardButton("-"),
        types.KeyboardButton("*"),
        types.KeyboardButton("/"),
    )

    keyboard.add(
        types.KeyboardButton("Weather 🌤"),
        types.KeyboardButton("Help"),
        types.KeyboardButton("Questions"),
    )

    return keyboard

