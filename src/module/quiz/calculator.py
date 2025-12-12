"""
Модуль для подсчета результатов теста
"""

from src.module.quiz.questions import QUESTIONS


def calculate_results(answers: dict) -> dict:
    """
    Подсчитывает результаты теста на основе ответов
    
    Args:
        answers: словарь {question_id: answer} где answer = 'a', 'b' или 'c'
    
    Returns:
        словарь с результатами подсчета
    """
    if not answers or len(answers) < len(QUESTIONS):
        return None
    
    # Подсчет ответов по типам
    count_a = 0
    count_b = 0
    count_c = 0
    
    # Подсчет по блокам
    blocks = {1: {"a": 0, "b": 0, "c": 0},
              2: {"a": 0, "b": 0, "c": 0},
              3: {"a": 0, "b": 0, "c": 0},
              4: {"a": 0, "b": 0, "c": 0},
              5: {"a": 0, "b": 0, "c": 0}}
    
    for question in QUESTIONS:
        q_id = question["id"]
        if q_id in answers:
            answer = answers[q_id]
            count_a += 1 if answer == "a" else 0
            count_b += 1 if answer == "b" else 0
            count_c += 1 if answer == "c" else 0
            
            block = question["block"]
            blocks[block][answer] += 1
    
    # Определение стиля руководства
    total = len(QUESTIONS)
    b_percentage = (count_b / total) * 100 if total > 0 else 0
    
    # Интерпретация результатов
    if b_percentage >= 60:
        style = "Зрелый руководитель"
        description = (
            "Портрет зрелого, рефлексирующего руководителя, который стремится "
            "балансировать результат и человеческий фактор, использует современные "
            "инструменты управления и избегает ключевых ошибок."
        )
    elif count_a + count_c > count_b and (count_a > count_c or count_c > count_a * 1.5):
        if count_a > count_c:
            style = "Слабый руководитель"
            description = (
                "В стиле руководства присутствуют черты, описанные как \"ошибки слабого руководителя\". "
                "Есть риск демотивации команды и создания токсичной среды. Рекомендуется развивать "
                "навыки делегирования, обратной связи и баланса между результатом и отношениями."
            )
        else:
            style = "Пассивный руководитель"
            description = (
                "Руководитель может недостаточно активно формировать среду и процессы, "
                "что ведет к неопределенности и разобщенности в команде. Рекомендуется "
                "проявлять больше инициативы в управлении и принятии решений."
            )
    else:
        style = "Смешанный стиль"
        description = (
            "В вашем стиле руководства присутствуют элементы разных подходов. "
            "Рекомендуется развивать навыки, соответствующие ответам \"б\" в вопросах, "
            "для более эффективного управления командой."
        )
    
    return {
        "total_questions": total,
        "answered": len(answers),
        "counts": {
            "a": count_a,
            "b": count_b,
            "c": count_c
        },
        "percentages": {
            "a": round((count_a / total) * 100, 1),
            "b": round(b_percentage, 1),
            "c": round((count_c / total) * 100, 1)
        },
        "blocks": blocks,
        "style": style,
        "description": description
    }


def format_result_text(results: dict) -> str:
    """
    Форматирует результаты теста в читаемый текст
    """
    if not results:
        return "Результаты теста недоступны."
    
    text = "📊 РЕЗУЛЬТАТЫ ТЕСТА\n\n"
    text += f"✅ Пройдено вопросов: {results['answered']}/{results['total_questions']}\n\n"
    
    text += "📈 Распределение ответов:\n"
    text += f"• Ответов 'а': {results['counts']['a']} ({results['percentages']['a']}%)\n"
    text += f"• Ответов 'б': {results['counts']['b']} ({results['percentages']['b']}%)\n"
    text += f"• Ответов 'в': {results['counts']['c']} ({results['percentages']['c']}%)\n\n"
    
    text += f"🎯 Стиль руководства: {results['style']}\n\n"
    text += f"📝 Описание:\n{results['description']}\n\n"
    
    text += "💡 Рекомендации:\n"
    if results['percentages']['b'] < 50:
        text += "• Старайтесь чаще выбирать ответы типа 'б' - они отражают баланс между результатом и отношениями\n"
        text += "• Развивайте навыки обратной связи и делегирования\n"
        text += "• Учитесь балансировать контроль и доверие к команде\n"
    else:
        text += "• Продолжайте развивать навыки управления\n"
        text += "• Обращайте внимание на области, где ответы 'б' были реже\n"
    
    return text

