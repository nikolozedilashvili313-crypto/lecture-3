
from datetime import date
from enum import Enum
from typing import Optional
import re

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator, model_validator

app = FastAPI(title="Task Creation API")



class Priority(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"
    urgent = "urgent"


class TaskStatus(str, Enum):
    todo = "todo"
    in_progress = "in_progress"
    done = "done"



class TaskCreateRequest(BaseModel):
    title: str = Field(min_length=3, max_length=100)
    description: Optional[str] = Field(default=None, max_length=500)
    estimated_hours: float = Field(ge=0, le=100)
    task_code: str
    priority: Priority
    status: TaskStatus
    start_date: date
    due_date: date


    @field_validator("task_code")
    @classmethod
    def validate_task_code(cls, value):
        if not re.fullmatch(r"TSK-\d{3}", value):
            raise ValueError("task_code must be in format TSK-101")
        return value

    
    @model_validator(mode="after")
    def validate_dates(self):
        if self.due_date < self.start_date:
            raise ValueError(
                "due_date cannot be earlier than start_date"
            )
        return self



tasks = []



@app.get("/tasks/options")
def get_task_options():
    return {
        "priority": [item.value for item in Priority],
        "status": [item.value for item in TaskStatus]
    }



@app.post("/tasks", status_code=201)
def create_task(task: TaskCreateRequest):
    new_task = task.model_dump(mode="json")
    new_task["id"] = len(tasks) + 1
    tasks.append(new_task)

    return new_task



@app.get("/tasks")
def get_tasks():
    return tasks
