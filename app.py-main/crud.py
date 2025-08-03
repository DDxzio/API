from typing import List, Optional
import models

tasks_db: List[models.Task] = []
current_id = 1

def create_task(task_create: models.TaskCreate) -> models.Task:
    global current_id
    task = models.Task(id=current_id, title=task_create.title, due_date=task_create.due_date, done=False)
    tasks_db.append(task)
    current_id += 1
    return task

def get_all_tasks() -> List[models.Task]:
    return tasks_db

def get_task(task_id: int) -> Optional[models.Task]:
    for task in tasks_db:
        if task.id == task_id:
            return task
    return None

def update_task(task_id: int, task_update: models.TaskUpdate) -> Optional[models.Task]:
    task = get_task(task_id)
    if not task:
        return None
    if task_update.title is not None:
        task.title = task_update.title
    if task_update.due_date is not None:
        task.due_date = task_update.due_date
    if task_update.done is not None:
        task.done = task_update.done
    return task

def delete_task(task_id: int) -> bool:
    global tasks_db
    for i, task in enumerate(tasks_db):
        if task.id == task_id:
            del tasks_db[i]
            return True
    return False
