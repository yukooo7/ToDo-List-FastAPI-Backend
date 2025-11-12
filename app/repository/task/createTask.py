from typing import Optional
from sqlalchemy.orm import Session
from sqlalchemy import select 
from app.models.task import Task
from app.schemas.task import CreateTask

def create_task(db: Session, data:CreateTask) -> Optional[Task]:
    task = Task(**data.model_dump())

    db.add(task)
    db.commit()
    db.refresh(task)
    return task 