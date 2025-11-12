from sqlalchemy import Boolean, Column, DateTime, Integer, String, func
from sqlalchemy.orm import ForeignKey
from  app.db.base import Base


class Task(Base):
    __tablename__ = "tasks"
    id  = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable = False)
    discripton = Column(String, nullable = False)
    status = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now)
    user_id = Column(Integer, ForeignKey("users.id"), nullable= False)