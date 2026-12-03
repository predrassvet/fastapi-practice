from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from db import init_db, add_task_to_db, get_all_tasks, delete_task, mark_done, get_task

app = FastAPI()
init_db()

@app.get("/")
def message() -> dict:
    mess = {"message" : "привет"}
    return mess

@app.get("/hello/{name}")
def hello(name: str) -> dict:
    answer = {"hello" : f"hello {name}"}
    return answer

@app.get("/square/{number}")
def square(number: int) -> int:
    return number * number 

@app.get("/tasks")
def get_tasks() -> list[dict]:
    all_tasks = get_all_tasks()
    list_id = []
    for task in all_tasks:
        list_id.append({"id" : task[0], "name" : task[1], "deadline" : task[2], "done" : task[3]})
    return list_id

class Task(BaseModel):
    name: str
    deadline: str

@app.post("/tasks")
def task_name(task: Task) -> dict:
    add_task_to_db(task.name, task.deadline)
    return {"message" : "Задача сохранена", "name" : task.name}

@app.delete("/tasks/{task_id}")
def remove_task(task_id: int) -> dict:
    count_del = delete_task(task_id)
    if count_del == 1:
        return {"message" : "Задача удалена", "id" : task_id}
    else:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    
@app.patch("/tasks/")
def update_task_done(task_id: int) -> dict:
    cnt_mr_done = mark_done(task_id)
    if cnt_mr_done == 1:
        return {"message" : "Задача отмечена выполненной", "id" : task_id}
    else:
        raise HTTPException(status_code=404, detail="Задача не найдена")

@app.get("/tasks/{task_id}")
def view_one_task(task_id: int) -> dict:
    task = get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Задача не найдена")
    return {"id" : task[0], "name" : task[1], "deadline" : task[2], "done" : task[3]}
