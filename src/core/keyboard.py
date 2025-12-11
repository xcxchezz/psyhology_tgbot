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
        markup = types.ReplyKeyboardMarkup(
            resize_keyboard=True,
            row_width=2,
            one_time_keyboard=True
        )

        btn1 = types.KeyboardButton("1")
        btn2 = types.KeyboardButton("2")
        btn3 = types.KeyboardButton("3")
        btn4 = types.KeyboardButton("4")

        markup.add(btn1, btn2, btn3, btn4)

        return markup
