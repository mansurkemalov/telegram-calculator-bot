import telebot
from weather import get_weather
from telebot import types

TOKEN = "8505586604:AAGs97ctbzMHqjI8wc5K_KPyJf29k1Oz4fs"

bot = telebot.TeleBot(TOKEN)

user_operation = {}
user_state = {}


@bot.message_handler(commands=["start"])
def start(message):

    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)

    keyboard.add(
        types.KeyboardButton("+"),
        types.KeyboardButton("-"),
        types.KeyboardButton("*"),
        types.KeyboardButton("/"),
    )

    bot.send_message(message.chat.id, "Выбери операцию кнопкой", reply_markup=keyboard)


@bot.message_handler(func=lambda message: True)
def calculator(message):

    text = message.text.strip()

    if text == "Weather 🌤":
        user_state[message.chat.id] = "weather"
        bot.send_message(message.chat.id, "Введи город")
        return

    if user_state.get(message.chat.id) == "weather":
        city = text
        result = get_weather(city)

        bot.send_message(message.chat.id, result)

        user_state[message.chat.id] = None
        return




    if text in ["+", "-", "*", "/"]:
        user_operation[message.chat.id] = text
        bot.send_message(message.chat.id, "Введите два числа через пробел")
        return

    if message.chat.id not in user_operation:
        bot.send_message(message.chat.id, "Сначала выбери операцию кнопкой")
        return

    parts = text.split()

    if len(parts) != 2:
        bot.send_message(message.chat.id, "Нужно ввести два числа")
        return

    try:
        a = float(parts[0])
        b = float(parts[1])
        op = user_operation[message.chat.id]

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                bot.send_message(message.chat.id, "Деление на ноль")
                return
            result = a / b

        bot.send_message(message.chat.id, "Ответ: " + str(result))

    except Exception:
        bot.send_message(message.chat.id, "Ошибка ввода")


bot.polling()
