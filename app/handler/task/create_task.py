from fastapi import APIRouter, Depends, status
import logging
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.task import TaskOut, CreateTask
from app.service.task.сreatTask import create_task_service
from app.models.task import Task
from app.api.dependencies import get_current_user_id

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Task"])

@router.post("/create_task", response_model=TaskOut)
def creta_task_route(data: CreateTask, db: Session = Depends(get_db), user_id: int = Depends(get_current_user_id)):
    task = create_task_service(db=db, data=data, user_id=user_id)
    logger.info("task succeeded", extra={"title": data.title})
    return task
