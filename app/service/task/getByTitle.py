from app.repository.task.getTaskByTitle import get_task_by_title as get_task_by_title_repo
from app.schemas.task import TaskOut
from typing import List
from sqlalchemy.orm import Session

def get_task_by_title(db: Session, title: str, user_id: int)-> List[TaskOut]:
    tasks = get_task_by_title_repo(db ,title, user_id)
    return tasks