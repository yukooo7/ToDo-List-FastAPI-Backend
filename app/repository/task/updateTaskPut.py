from typing import Optional
from app.schemas.task import TaskUpdate, TaskOut
from app.models.task import Task
from sqlalchemy.orm import Session
from sqlalchemy import select, and_
from app.core.exeptions import TaskNotFound




def update_task_put(db: Session, task_id: int, user_id: int, data: TaskUpdate)-> Optional[TaskOut]:
    stmt = select(Task).where(and_(Task.id == task_id,
                                   Task.user_id ==user_id))
    task = db.execute(stmt)
    result = task.scalar_one_or_none()
    
    if result is None:
        raise TaskNotFound()
    for k, v in data.model_dump().items():
        setattr(result, k, v)
    
    db.commit()
    db.refresh(result)
    return TaskOut.model_validate(result)

