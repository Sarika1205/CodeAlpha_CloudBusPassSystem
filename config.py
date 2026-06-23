import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "supersecretkey")
    
    # If DATABASE_URL exists (cloud), use it
    # otherwise use local SQLite
    database_url = os.getenv("DATABASE_URL")

    if database_url:
        # Render/Postgres may give postgres://, SQLAlchemy prefers postgresql://
        if database_url.startswith("postgres://"):
            database_url = database_url.replace("postgres://", "postgresql://", 1)
        SQLALCHEMY_DATABASE_URI = database_url
    else:
        SQLALCHEMY_DATABASE_URI = "sqlite:///" + os.path.join(BASE_DIR, "buspass.db")

    SQLALCHEMY_TRACK_MODIFICATIONS = False