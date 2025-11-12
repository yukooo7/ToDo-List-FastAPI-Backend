import logging
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.user import RgisterRequest, UserResponse
from app.service.user.register import register_user

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Auth"])

@router.post("/register",response_model=UserResponse)
def register(request: RgisterRequest, db:Session = Depends(get_db)):
    new_user =register_user(db=db, data = request)
    logger.info("register succeeded", extra={"username": request.username})
    return  new_user



    