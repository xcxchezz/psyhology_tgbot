import os

from dotenv import load_dotenv

load_dotenv()
DATABASE_PATH = os.getenv('DATABASE_PATH')
STATIC_DIR = os.getenv('STATIC_DIR')