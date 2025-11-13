from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskOut
from app.service.task.delete_task import  delete_task
from app.api.dependencies import get_current_user_id 

router = APIRouter(tags=["Task"])

@router.delete("/delete/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_task(task_id: int, db: Session = Depends(get_db), user_id = Depends(get_current_user_id)):
    task = delete_task(db=db, task_id=task_id, user_id=user_id)
    if task:
        return "Удаление успешно"
