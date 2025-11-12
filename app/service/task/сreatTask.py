from sqlalchemy.orm import Session
from app.schemas.task import CreateTask
from app.repository.task.createTask import create_task as repo_creat_t


def create_task_service(db: Session, data: CreateTask):
    task = repo_creat_t(db, data)
    return task