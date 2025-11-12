from app.repository.task import getAllUserTasks
from app.schemas.task import TaskOut
from typing import List
from sqlalchemy import Session

def get_all_task(db: Session,  user_id: int)-> List[TaskOut]:
    tasks = getAllUserTasks(db, user_id)
    return [TaskOut.model_validate(i) for i in tasks]