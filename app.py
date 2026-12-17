from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Literal, Optional

app = FastAPI(
    description="Task Management by: Ashwin Yadav-131",
)

class Task(BaseModel):
    task_id: int
    title: str
    description: str
    status: Literal["pending", "in_progress", "completed"]

class TaskStatus(BaseModel):
    status: Literal["pending", "in_progress", "completed"]

tasks = []


@app.post("/task")
def add_task(task: Task):
    tasks.append(task)
    return task

@app.get("/task")
def get_tasks(status: Optional[str] = None):
    if status:
        return [t for t in tasks if t.status == status]
    return tasks

@app.get("/task/{task_id}")
def get_task(task_id: int):
    for t in tasks:
        if t.task_id == task_id:
            return t

    raise HTTPException(404, "Task not found")


@app.patch("/task/{task_id}/status")
def update_status(task_id: int, data: TaskStatus):
    for t in tasks:
        if t.task_id == task_id:
            t.status = data.status
            return t

    raise HTTPException(404, "Task not found")

@app.get("/task")
def get_tasks(status: Optional[Literal[
    "pending", "in_progress", "completed"
]] = None):
    if status:
        return [t for t in tasks if t.status == status]
    return tasks

@app.get("/")
def home():
    return {"message": "Task Tracker API is running"}