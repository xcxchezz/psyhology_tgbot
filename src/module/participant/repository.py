from sqlalchemy.orm import Session


class ParticipantRepository:
    def __init__(self, session: Session):
        self.session = session

    def create_participant(self, participant_id: int):
        pass

    def check_participant_exists(self, participant_id: int):
        pass

    def delete_participant_result(self, participant_id: int):
        pass

    def add_or_replace_result_field(self, participant_id: int, field: str, val: int):
        pass

    def get_result_field(self, participant_id: int, field):
        pass
