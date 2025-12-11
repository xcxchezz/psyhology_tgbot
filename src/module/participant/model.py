from sqlalchemy import Column, Integer, JSON

from src.core.database import Base


class Participant(Base):
    __tablename__ = "participant"
    id = Column(Integer, primary_key=True)
    test_result = Column(JSON)
