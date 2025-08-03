from pydantic import BaseModel, Field
from typing import Optional
from datetime import date

class TaskBase(BaseModel):
    title: str = Field(..., example="Estudar")
    due_date: date = Field(..., example="2025-08-10")

class TaskCreate(TaskBase):
    pass

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    due_date: Optional[date] = None
    done: Optional[bool] = None

class Task(TaskBase):
    id: int
    done: bool = False

    class Config:
        orm_mode = True
