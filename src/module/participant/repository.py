from sqlalchemy.orm import Session
from sqlalchemy import select
from sqlalchemy.orm.attributes import flag_modified

from src.module.participant.model import Participant


class ParticipantRepository:
    def __init__(self, session: Session):
        self.session = session

    def create_participant(self, participant_id: int):
        """Создает нового участника с пустым результатом теста"""
        participant = Participant(id=participant_id, test_result={})
        self.session.add(participant)
        self.session.commit()

    def check_participant_exists(self, participant_id: int) -> bool:
        """Проверяет существование участника по ID"""
        stmt = select(Participant).where(Participant.id == participant_id)
        result = self.session.execute(stmt)
        return result.scalar_one_or_none() is not None

    def delete_participant_result(self, participant_id: int):
        """Удаляет результат теста участника (оставляет пустой словарь)"""
        stmt = select(Participant).where(Participant.id == participant_id)
        participant = self.session.execute(stmt).scalar_one_or_none()
        if participant:
            participant.test_result = {}
            self.session.commit()

    def add_or_replace_result_field(self, participant_id: int, field: str, val):
        """Добавляет или заменяет поле в результатах теста участника"""
        stmt = select(Participant).where(Participant.id == participant_id)
        participant = self.session.execute(stmt).scalar_one_or_none()

        if not participant:
            # Если участника нет, создаем его
            participant = Participant(id=participant_id, test_result={})
            self.session.add(participant)

        # Инициализируем test_result если он None
        if participant.test_result is None:
            participant.test_result = {}

        flag_modified(participant, "test_result")
        # Обновляем или добавляем поле
        participant.test_result[field] = val
        self.session.commit()

    def get_result_field(self, participant_id: int, field: str):
        """Получает значение поля из результатов теста участника"""
        stmt = select(Participant).where(Participant.id == participant_id)
        participant = self.session.execute(stmt).scalar_one_or_none()

        if not participant or not participant.test_result:
            return None

        return participant.test_result.get(field)

    def get_participant(self, participant_id: int) -> Participant | None:
        """Получает участника по ID"""
        stmt = select(Participant).where(Participant.id == participant_id)
        return self.session.execute(stmt).scalar_one_or_none()

    def get_test_result(self, participant_id: int) -> dict | None:
        """Получает полный результат теста участника"""
        participant = self.get_participant(participant_id)
        if not participant:
            return None
        return participant.test_result or {}
