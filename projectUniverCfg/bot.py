
import os
import sys
import django
import telebot

# путь к django проекту
sys.path.append(
    "/Users/mans/vs projects/Python UNIVER/project Univer/django_project/mysite"
)

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mysite.settings")
django.setup()

from config import TOKEN
from handlers import start, calculator, help_command

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start"])
def start_handler(message):
    start(bot, message)


@bot.message_handler(commands=["help"])
def help_handler(message):
    help_command(bot, message)


@bot.message_handler(func=lambda message: True)
def main_handler(message):
    calculator(bot, message)


bot.polling()
