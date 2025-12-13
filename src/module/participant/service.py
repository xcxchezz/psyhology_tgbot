from src.module.participant.repository import ParticipantRepository
from src.module.quiz.calculator import calculate_results, format_result_text


class ParticipantService:
    def __init__(self, repository: ParticipantRepository):
        self.repository = repository

    def create_participant(self, participant_id: int):
        self.repository.create_participant(participant_id)

    def check_participant_exists(self, participant_id: int):
        return self.repository.check_participant_exists(participant_id)

    def delete_participant_result(self, participant_id: int):
        self.repository.delete_participant_result(participant_id)

    def add_or_replace_result_field(self, participant_id: int, field: str, val):
        self.repository.add_or_replace_result_field(participant_id, field, val)

    def get_test_data(self, participant_id: int) -> dict:
        """Получает данные теста участника"""
        test_result = self.repository.get_test_result(participant_id)
        if not test_result:
            return {
                "current_question": 0,
                "answers": {},
                "completed": False,
                "results": None
            }
        return {
            "current_question": test_result.get("current_question", 0),
            "answers": test_result.get("answers", {}),
            "completed": test_result.get("completed", False),
            "results": test_result.get("results")
        }

    def save_answer(self, participant_id: int, question_id: int, answer: str):
        """Сохраняет ответ на вопрос"""
        test_result = self.repository.get_test_result(participant_id)
        if not test_result:
            test_result = {"answers": {}, "current_question": 0, "completed": False}
        
        if "answers" not in test_result:
            test_result["answers"] = {}
        
        test_result["answers"][question_id] = answer
        test_result["current_question"] = question_id + 1
        
        self.repository.add_or_replace_result_field(participant_id, "answers", test_result["answers"])
        self.repository.add_or_replace_result_field(participant_id, "current_question", test_result["current_question"])

    def complete_test(self, participant_id: int):
        """Завершает тест и вычисляет результаты"""
        test_result = self.repository.get_test_result(participant_id)
        if not test_result or "answers" not in test_result:
            return None
        
        answers = test_result["answers"]
        results = calculate_results(answers)
        
        if results:
            self.repository.add_or_replace_result_field(participant_id, "completed", True)
            self.repository.add_or_replace_result_field(participant_id, "results", results)
        
        return results

    def reset_test(self, participant_id: int):
        """Сбрасывает результаты теста для повторного прохождения"""
        self.repository.add_or_replace_result_field(participant_id, "current_question", 0)
        self.repository.add_or_replace_result_field(participant_id, "answers", {})
        self.repository.add_or_replace_result_field(participant_id, "completed", False)
        self.repository.add_or_replace_result_field(participant_id, "results", None)

    def get_beautified_result(self, participant_id: int) -> str | None:
        """Возвращает отформатированные результаты теста"""
        test_result = self.repository.get_test_result(participant_id)
        if not test_result or not test_result.get("completed"):
            return None
        
        results = test_result.get("results")
        if not results:
            answers = test_result.get("answers", {})
            results = calculate_results(answers)
            if results:
                self.repository.add_or_replace_result_field(participant_id, "results", results)
        
        if results:
            return format_result_text(results)
        return None
