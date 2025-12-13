from telebot import types


class KeyboardManager:
    @staticmethod
    def get_main_menu():
        markup = types.ReplyKeyboardMarkup(
            resize_keyboard=True,
            row_width=2,
            one_time_keyboard=False
        )

        btn_retake = types.KeyboardButton("Перепройти тест")
        btn_result = types.KeyboardButton("Посмотреть результат")

        markup.add(btn_retake, btn_result)
        return markup

    @staticmethod
    def get_quiz_answers():
        """Клавиатура для ответов на вопросы теста (а, б, в)"""
        markup = types.ReplyKeyboardMarkup(
            resize_keyboard=True,
            row_width=3,
            one_time_keyboard=True
        )

        btn_a = types.KeyboardButton("а")
        btn_b = types.KeyboardButton("б")
        btn_c = types.KeyboardButton("в")
        btn_cancel = types.KeyboardButton("Отменить тест")

        markup.add(btn_a, btn_b, btn_c)
        markup.add(btn_cancel)
        return markup
