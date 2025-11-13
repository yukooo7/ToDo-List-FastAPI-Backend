from app.repository.task.deleteTask import delete_task as delete_task_repo
from sqlalchemy.orm import Session
from fastapi import HTTPException, status


def delete_task(db: Session, task_id :int, user_id :int)-> None:
    deleted_task = delete_task_repo(db, task_id, user_id)
    if not deleted_task:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, 
                            detail="Задача с таким ID не найдена или не принадлежит текущему пользователю.")
    
