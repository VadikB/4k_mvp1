# fastapi.py
from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional

from db_config import SessionLocal
from models import User

app = FastAPI()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Модели запросов/ответов
class PhoneRequest(BaseModel):
    phone_number: str
git
class UserStatusResponse(BaseModel):
    exists: bool
    user_id: Optional[int] = None
    requires_registration: bool
    message: str

class UserRegistrationRequest(BaseModel):
    phone_number: str
    full_name: str
    role: str  # "линейный сотрудник", "менеджер", "лидер"
    job_instruction: str

# Эндпоинт для проверки пользователя
@app.post("/api/user/check", response_model=UserStatusResponse)
def check_user(request: PhoneRequest, db: Session = Depends(get_db)):
    """
    Проверяет, существует ли пользователь с таким номером телефона
    """
    user = db.query(User).filter(User.phone_number == request.phone_number).first()
    
    if not user:
        return UserStatusResponse(
            exists=False,
            requires_registration=True,
            message="Пользователь не найден"
        )
    
    # Проверяем, заполнены ли все данные
    if user.full_name and user.role and user.job_instruction:
        return UserStatusResponse(
            exists=True,
            user_id=user.id,
            requires_registration=False,
            message="Пользователь найден"
        )
    else:
        return UserStatusResponse(
            exists=True,
            user_id=user.id,
            requires_registration=True,
            message="Данные пользователя неполные"
        )

# Эндпоинт для регистрации/обновления пользователя
@app.post("/api/user/register")
def register_user(request: UserRegistrationRequest, db: Session = Depends(get_db)):
    """
    Создает нового пользователя или обновляет существующего
    """
    user = db.query(User).filter(User.phone_number == request.phone_number).first()
    
    if user:
        # Обновляем существующего
        user.full_name = request.full_name
        user.role = request.role
        user.job_instruction = request.job_instruction
    else:
        # Создаем нового
        user = User(
            phone_number=request.phone_number,
            full_name=request.full_name,
            role=request.role,
            job_instruction=request.job_instruction
        )
        db.add(user)
    
    db.commit()
    db.refresh(user)
    
    return {"id": user.id, "message": "Пользователь сохранен"}