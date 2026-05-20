from operations import calculate
from keyboards import main_keyboard
from help_text import HELP_TEXT, QUESTIONS_TEXT
from weather import get_weather
from core.models import UserQuery

user_operation = {}
user_state = {}


def start(bot, message):
    bot.send_message(message.chat.id, "Выбери действие", reply_markup=main_keyboard())


def help_command(bot, message):
    bot.send_message(message.chat.id, HELP_TEXT)


def questions(bot, message):
    bot.send_message(message.chat.id, QUESTIONS_TEXT)


def calculator(bot, message):

    # сохранение в базу данных
    UserQuery.objects.create(chat_id=message.chat.id, message=message.text)

    text = message.text.strip()

    # погода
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

    # операции калькулятора
    if text in ["+", "-", "*", "/"]:
        user_operation[message.chat.id] = text

        bot.send_message(message.chat.id, "Введите два числа через пробел")
        return

    # help
    if text.lower() == "help":
        help_command(bot, message)
        return

    # questions
    if text.lower() == "questions":
        questions(bot, message)
        return

    # дополнительные команды
    if text.lower() == "hi":
        bot.send_message(message.chat.id, "Привет 👋")
        return

    if text.lower() == "bye":
        bot.send_message(message.chat.id, "Пока 👋")
        return

    if text.lower() == "creator":
        bot.send_message(message.chat.id, "Создатель бота: Мансур")
        return

    if text.lower() == "python":
        bot.send_message(message.chat.id, "Python — язык программирования")
        return

    if text.lower() == "time":
        bot.send_message(message.chat.id, "Бот показывает время")
        return

    if text.lower() == "date":
        bot.send_message(message.chat.id, "Сегодняшняя дата")
        return

    # проверка операции
    if message.chat.id not in user_operation:
        bot.send_message(message.chat.id, "Сначала выбери операцию")
        return

    parts = text.split()

    if len(parts) != 2:
        bot.send_message(message.chat.id, "Нужно ввести два числа")
        return

    try:
        a = float(parts[0])
        b = float(parts[1])

        op = user_operation[message.chat.id]

        result = calculate(a, b, op)

        bot.send_message(message.chat.id, "Ответ: " + str(result))

    except Exception:
        bot.send_message(message.chat.id, "Ошибка ввода")
