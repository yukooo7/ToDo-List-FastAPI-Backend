from pydantic import  BaseModel, Field
from datetime import datetime


class CreateTask(BaseModel):
    title: str = Field(..., min_length=1, max_length= 128)
    discripton: str = Field(..., min_length=1)
    user_id: int 

class TaskOut(BaseModel):
    title: str
    discripton: str
    status: bool
    created_at: datetime
    user_id: int

    model_config = {
        "from_attributes" : True
    }
class TaskUpdate(BaseModel):
    title: str = Field(min_length=1, max_length= 128)
    discripton: str = Field(min_length=1)
    status: bool 