from sqlalchemy.orm import Session
from app.schemas.user import RgisterRequest, TokenResponse
from app.core.security import get_password_hash
from app.repository.user.getUserByUsername import get_user_by_username
from app.models.user import User
from fastapi import HTTPException, status


def register_user(db: Session, data: RgisterRequest) -> str:
    user = get_user_by_username(db, data.username)
    if user :
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Пользовател с таким именем уже существует")
    
    new_hashed_password = get_password_hash(data.password)
    new_user = User(
        username=data.username,
        hashed_password= new_hashed_password
    )
    try:
        db.add(new_user)
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_501_NOT_IMPLEMENTED, detail="При создание пользоватля прозошло ошибка")


    return new_user
    # setting = get_settings()
    # expire_delta = timedelta(minutes=setting.access_token_expire_minutes)
    # return create_access_token(subject=str(new_user.id), expires_delta=expire_delta)