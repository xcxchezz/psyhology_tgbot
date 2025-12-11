import os

import telebot
from dotenv import load_dotenv
from telebot.types import Message

from src.core.database import init_tables
from src.core.dependencies import get_participant_service
from src.core.keyboard import KeyboardManager
from src.module.participant.service import ParticipantService

load_dotenv()
API_TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(API_TOKEN)

init_tables()
service: ParticipantService = get_participant_service()


@bot.message_handler(commands=['start'])
def handle_start(message: Message):
    participant_id = message.from_user.id
    try:
        if not service.check_participant_exists(participant_id):
            service.create_participant(participant_id)
        bot.send_message(participant_id, "Что дальше?", reply_markup=KeyboardManager.get_main_menu())
    except Exception as e:
        handle_error(participant_id, str(e))


@bot.message_handler(func=lambda m: m.text == 'Посмотреть результат')
def handle_result(message: Message):
    participant_id = message.from_user.id
    try:
        res = service.get_beautified_result(participant_id)
        if not res:
            bot.send_message(participant_id, "Вы пока что не проходили тест")
            handle_start(message)
    except Exception as e:
        handle_error(participant_id, str(e))


@bot.message_handler(commands=['help'])
def handle_help(message):
    pass


def handle_error(participant_id: int, exception_info: str):
    bot.send_message(participant_id, "Error! " + exception_info)


if __name__ == '__main__':
    print("Starting bot")
    bot.infinity_polling()
