from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select 
from app.models.task import Task
from app.schemas.task import CreateTask

def create_task(db: Session, data:CreateTask, user_id: int) -> Optional[Task]:
    task = Task(title=data.title, discripton=data.discripton, user_id= user_id)

    db.add(task)
    db.commit()
    db.refresh(task)
    return task 