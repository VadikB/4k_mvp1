# db_config.py
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

load_dotenv()

# Используйте ваши реальные параметры подключения
DATABASE_URL = os.getenv(
    'DATABASE_URL', 
    'postgresql://username:password@localhost:5432/your_db_name'
)
print(DATABASE_URL)
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)