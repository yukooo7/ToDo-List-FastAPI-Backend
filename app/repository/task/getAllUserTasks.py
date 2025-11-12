from sqlalchemy.orm  import Session
from sqlalchemy import select
from app.models.task import Task
from typing import List
from app.schemas.task import TaskOut


def all_users_tasks(db:Session, user_id: int) -> List[TaskOut]:

    stmt = select(Task).where(Task.user_id == user_id)
    result = db.scalars(stmt).all()
    if not result:
        return []
    return [TaskOut.model_validate(t) for t in result]
