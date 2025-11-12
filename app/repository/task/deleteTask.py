from sqlalchemy import select
from sqlalchemy.orm import Session, and_
from app.models.task import Task
from app.core.exeptions import TaskNotFound


def delete_task(db: Session, task_id: int, user_id: int)-> bool:
    stmt = select(Task).where(and_(
                              Task.id == task_id,
                              Task.user_id == user_id

                              ))
    task = db.execute(stmt)
    result = task.scalar_one_or_none()
    if result is None:
        raise TaskNotFound
    db.delete(result)
    db.commit()
    return {"Удалеине успешно": True}