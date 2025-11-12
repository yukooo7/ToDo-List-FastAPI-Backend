from sqlalchemy import select
from sqlalchemy.orm import Session, and_
from typing import List
from app.models.task import Task
from app.schemas.task import TaskOut

def get_task_by_title(db: Session, title:str, user_id: int) -> List[TaskOut]:
    stmt = select(Task).where(
        and_(
            Task.title.ilike(f"%{title.strip()}%"),
            Task.user_id == user_id
        )
    )
    result = db.scalars(stmt).all()

    if not result:
        return []
    return [TaskOut.model_validate(i) for i in result]
    
    # Product.name.ilike(f'%{title.strip()}%')))