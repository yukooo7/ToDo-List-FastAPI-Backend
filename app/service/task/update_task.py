from app.repository.task.updateTaskPut import update_task_put
from app.schemas.task import  TaskUpdate
from sqlalchemy.orm import Session

def update_task(db: Session, task_id: int, user_id: int, data: TaskUpdate):
    task = update_task_put(db, task_id, user_id, data)
    return task