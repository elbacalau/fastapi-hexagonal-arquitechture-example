from dotenv import load_dotenv
import os
import logging

from sqlalchemy import create_engine
from sqlalchemy.orm import  sessionmaker, declarative_base

load_dotenv()



DATABASE_URL = os.environ.get('DATABASE_URL', None)

if DATABASE_URL is None:
    logging.error("Database url not found")

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autoflush=False,
    bind=engine
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()