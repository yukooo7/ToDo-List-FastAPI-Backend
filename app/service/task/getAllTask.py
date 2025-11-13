from app.repository.task.getAllUserTasks import all_users_tasks
from app.schemas.task import TaskOut
from typing import List
from sqlalchemy.orm import Session

def get_all_task(db: Session,  user_id: int)-> List[TaskOut]:
    tasks = all_users_tasks(db, user_id)
    return [TaskOut.model_validate(i) for i in tasks]