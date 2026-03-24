# models.py
from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'  # название вашей таблицы
    
    user_id = Column(Integer, primary_key=True)
    phone = Column(String)
    full_name = Column(String)
    role_id = Column(Integer)
    job_description = Column(Text)
    # добавьте другие поля, если нужны