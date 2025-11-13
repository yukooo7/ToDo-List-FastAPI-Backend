from fastapi import APIRouter

from app.handler.user.login import router as login_router
from app.handler.user.register import router as register_router
from app.handler.task.create_task import router as crear_task
from app.handler.task.update import router as update_route
from app.handler.task.get_by_title import router as gettask_router
from app.handler.task.get_all_tasks import router as getAlltask_router
from app.handler.task.delete import router as dealete_router

api_router = APIRouter()
api_router.include_router(login_router)
api_router.include_router(register_router)
api_router.include_router(crear_task)
api_router.include_router(gettask_router)
api_router.include_router(getAlltask_router)
api_router.include_router(dealete_router)
api_router.include_router(update_route)


