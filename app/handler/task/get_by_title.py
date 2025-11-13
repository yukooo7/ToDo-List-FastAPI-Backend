from typing import List
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskOut
from app.service.task.getByTitle import  get_task_by_title 
from app.api.dependencies import get_current_user_id

router = APIRouter(tags=["Task"])

@router.get("/tasks/search/{title}", response_model=List[TaskOut])
def read_task_by_title(title: str, db: Session = Depends(get_db), user_id = Depends(get_current_user_id)):
    tasks =  get_task_by_title(db=db, title=title, user_id=user_id)
    return tasks
