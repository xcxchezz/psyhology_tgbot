from src.module.participant.repository import ParticipantRepository


class ParticipantService:
    def __init__(self, repository: ParticipantRepository):
        self.repository = repository

    def create_participant(self, participant_id: int):
        self.repository.create_participant(participant_id)

    def check_participant_exists(self, participant_id: int):
        return self.repository.check_participant_exists(participant_id)

    def delete_participant_result(self, participant_id: int):
        self.repository.delete_participant_result(participant_id)

    def add_or_replace_result_field(self, participant_id: int, field: str, val: int):
        self.repository.add_or_replace_result_field(participant_id, field, val)

    def get_beautified_result(self, participant_id):
        pass
