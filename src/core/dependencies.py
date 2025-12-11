from sqlalchemy.orm import Session
from src.core.database import session_maker
from src.module.participant.repository import ParticipantRepository
from src.module.participant.service import ParticipantService


def get_session() -> Session:
    db = session_maker()
    try:
        return db
    except Exception:
        db.close()
        raise


def get_participant_repository() -> ParticipantRepository:
    return ParticipantRepository(get_session())

def get_participant_service() -> ParticipantService:
    return ParticipantService(get_participant_repository())
