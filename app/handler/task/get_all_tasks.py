from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas.task import TaskOut
from app.service.task.getAllTask import get_all_task
from app.api.dependencies import get_current_user_id  

router = APIRouter(tags=["Task"])

@router.get("/tasks", response_model=List[TaskOut])
def read_tasks(db: Session = Depends(get_db), user_id = Depends(get_current_user_id)):
    tasks = get_all_task(db=db, user_id=user_id)
    return tasks
