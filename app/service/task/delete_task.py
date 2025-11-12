from app.repository.task import deleteTask
from sqlalchemy import Session
from fastapi import HTTPException, status


def delete_task(db: Session, task_id :int, user_id :int)-> None:
    deleted_task = deleteTask(db, task_id, user_id)
    if not deleted_task:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail="Задача с таким ID не найдена или не принадлежит текущему пользователю.")
    
