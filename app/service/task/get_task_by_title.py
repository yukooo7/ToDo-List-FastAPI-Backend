from app.repository.task import getTaskByTitle
from app.schemas.task import TaskOut
from typing import List
from sqlalchemy import Session

def get_task_by_title(db: Session, title: str, user_id: int)-> List[TaskOut]:
    tasks = getTaskByTitle(db ,title, user_id)
    return [TaskOut.model_validate(t) for t in tasks]