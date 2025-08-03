from fastapi import FastAPI, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
from typing import List
import crud
import models

app = FastAPI(title="API de Tarefas")

templates = Jinja2Templates(directory="templates")  # sem 'app/' pois está na mesma pasta

app.mount("/static", StaticFiles(directory="static"), name="static")  # sem 'app/'

@app.get("/", response_class=None)
def home(request: Request):
    tasks = crud.get_all_tasks()
    return templates.TemplateResponse("index.html", {"request": request, "tasks": tasks})

@app.post("/tasks", response_model=models.Task, status_code=201)
def create_task(task_create: models.TaskCreate):
    return crud.create_task(task_create)

@app.get("/tasks", response_model=List[models.Task])
def list_tasks():
    return crud.get_all_tasks()

@app.get("/tasks/{task_id}", response_model=models.Task)
def get_task(task_id: int):
    task = crud.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task

@app.put("/tasks/{task_id}", response_model=models.Task)
def update_task(task_id: int, task_update: models.TaskUpdate):
    task = crud.update_task(task_id, task_update)
    if not task:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return task

@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    success = crud.delete_task(task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return RedirectResponse(url="/", status_code=303)
