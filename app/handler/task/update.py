from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.task import TaskOut, TaskUpdate
from app.service.task.update_task import update_task as update_task_service
from app.api.dependencies import get_current_user_id
from fastapi import APIRouter, Depends
import logging

logger = logging.getLogger(__name__)
router = APIRouter(tags=["Task"])

@router.patch("/update/{task_id}", response_model=TaskOut)
def update_task(data: TaskUpdate,task_id: int,db: Session = Depends(get_db) , user_id: int = Depends(get_current_user_id)):
    updater_task = update_task_service(db, task_id, user_id, data)
    return updater_task