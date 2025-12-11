from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

from src.core.config import DATABASE_PATH

Base = declarative_base()
engine = create_engine(f'sqlite:///{DATABASE_PATH}', echo=True)

session_maker = sessionmaker(bind=engine)
session = session_maker()


def init_tables():
    from src.module.participant.model import Participant
    Base.metadata.create_all(bind=engine)
