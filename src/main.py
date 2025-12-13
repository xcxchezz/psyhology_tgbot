import os
from random import randint

import telebot
from dotenv import load_dotenv
from telebot.types import Message

from src.core.config import STATIC_DIR
from src.core.database import init_tables
from src.core.dependencies import get_participant_service
from src.core.keyboard import KeyboardManager
from src.module.participant.service import ParticipantService
from src.module.quiz.questions import QUESTIONS, INSTRUCTION, TOTAL_QUESTIONS

load_dotenv()
API_TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(API_TOKEN)

init_tables()
service: ParticipantService = get_participant_service()


def format_question(question: dict, question_num: int) -> str:
    """Форматирует вопрос для отправки пользователю"""
    text = f"❓ Вопрос {question_num + 1} из {TOTAL_QUESTIONS}\n"
    text += f"📋 Блок: {question['block_name']}\n\n"
    text += f"{question['text']}\n\n"
    text += "Варианты ответов:\n"
    text += f"а) {question['answers']['a']}\n\n"
    text += f"б) {question['answers']['b']}\n\n"
    text += f"в) {question['answers']['c']}\n\n"
    return text


def send_question(participant_id: int, question_id: int):
    """Отправляет вопрос пользователю"""
    if question_id >= TOTAL_QUESTIONS:
        complete_test(participant_id)
        return

    question = QUESTIONS[question_id]
    question_text = format_question(question, question_id)

    bot.send_message(
        participant_id,
        question_text,
        reply_markup=KeyboardManager.get_quiz_answers()
    )


def complete_test(participant_id: int):
    """Завершает тест и показывает результаты"""
    results = service.complete_test(participant_id)

    if results:
        result_text = service.get_beautified_result(participant_id)
        bot.send_message(
            participant_id,
            result_text,
            reply_markup=KeyboardManager.get_main_menu()
        )
        try:
            with open(STATIC_DIR + f'img{randint(1, 10)}.png', 'rb') as photo:
                bot.send_photo(participant_id, photo)
        except FileNotFoundError:
            print("Not found")
    else:
        bot.send_message(
            participant_id,
            "Произошла ошибка при подсчете результатов. Попробуйте пройти тест заново.",
            reply_markup=KeyboardManager.get_main_menu()
        )


@bot.message_handler(commands=['start'])
def handle_start(message: Message):
    participant_id = message.from_user.id
    try:
        if not service.check_participant_exists(participant_id):
            service.create_participant(participant_id)
        bot.send_message(participant_id, "Что дальше?", reply_markup=KeyboardManager.get_main_menu())
    except Exception as e:
        handle_error(participant_id, str(e))


@bot.message_handler(func=lambda m: m.text == 'Перепройти тест')
def handle_start_test(message: Message):
    """Начинает тест заново или продолжает незавершенный"""
    participant_id = message.from_user.id
    try:
        test_data = service.get_test_data(participant_id)
        current_question = test_data["current_question"]

        if not test_data["completed"] and 0 < current_question < TOTAL_QUESTIONS:
            # Продолжаем незавершенный тест
            bot.send_message(
                participant_id,
                f"Продолжаем тест с вопроса {current_question + 1} из {TOTAL_QUESTIONS}."
            )
            send_question(participant_id, current_question)
        else:
            # Начинаем новый тест
            service.reset_test(participant_id)
            bot.send_message(participant_id, INSTRUCTION)
            send_question(participant_id, 0)
    except Exception as e:
        handle_error(participant_id, str(e))


@bot.message_handler(func=lambda m: m.text in ['а', 'б', 'в'])
def handle_answer(message: Message):
    """Обрабатывает ответы на вопросы теста"""
    participant_id = message.from_user.id
    answer_text = message.text

    try:
        test_data = service.get_test_data(participant_id)
        current_question = test_data["current_question"]

        if test_data["completed"]:
            bot.send_message(
                participant_id,
                "Вы уже прошли тест. Нажмите 'Перепройти тест' для повторного прохождения.",
                reply_markup=KeyboardManager.get_main_menu()
            )
            return

        if current_question >= TOTAL_QUESTIONS:
            complete_test(participant_id)
            return

        service.save_answer(participant_id, current_question, answer_text)
        next_question = current_question + 1
        send_question(participant_id, next_question)
    except Exception as e:
        handle_error(participant_id, str(e))


@bot.message_handler(func=lambda m: m.text == 'Отменить тест')
def handle_cancel_test(message: Message):
    """Отменяет прохождение теста"""
    participant_id = message.from_user.id
    try:
        service.reset_test(participant_id)
        bot.send_message(
            participant_id,
            "Тест отменен. Вы можете начать его заново в любое время.",
            reply_markup=KeyboardManager.get_main_menu()
        )
    except Exception as e:
        handle_error(participant_id, str(e))


@bot.message_handler(func=lambda m: m.text == 'Посмотреть результат')
def handle_result(message: Message):
    """Показывает результаты теста"""
    participant_id = message.from_user.id
    try:
        res = service.get_beautified_result(participant_id)
        if not res:
            bot.send_message(
                participant_id,
                "Вы пока что не проходили тест. Нажмите 'Перепройти тест' для начала.",
                reply_markup=KeyboardManager.get_main_menu()
            )
        else:
            bot.send_message(participant_id, res, reply_markup=KeyboardManager.get_main_menu())
            try:
                with open(STATIC_DIR + f'img{randint(1, 10)}.png', 'rb') as photo:
                    bot.send_photo(participant_id, photo)
            except FileNotFoundError:
                pass
    except Exception as e:
        handle_error(participant_id, str(e))


@bot.message_handler(commands=['help'])
def handle_help(message: Message):
    """Показывает справку"""
    help_text = (
        "📚 Справка по боту:\n\n"
        "/start - Начать работу с ботом\n"
        "Перепройти тест - Начать или перепройти тест на стиль руководства\n"
        "Посмотреть результат - Просмотреть результаты пройденного теста\n"
        "/help - Показать эту справку\n\n"
        "Тест состоит из 12 вопросов, разделенных на 5 блоков:\n"
        "• Личностные качества и ориентация\n"
        "• Коммуникация и обратная связь\n"
        "• Делегирование и доверие\n"
        "• Справедливость и атмосфера в команде\n"
        "• Развитие и мотивация"
    )
    bot.send_message(message.from_user.id, help_text)


def handle_error(participant_id: int, exception_info: str):
    """Обрабатывает ошибки"""
    bot.send_message(participant_id, f"❌ Ошибка! {exception_info}")


if __name__ == '__main__':
    print("Starting bot")
    bot.infinity_polling()
