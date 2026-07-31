from fastapi import FastAPI
from pydantic import BaseModel
from database import init_db, create_task, get_all_tasks, get_task, delete_task
from module2_tasks import call_ollama_async


app = FastAPI()
init_db()

class TaskCreate(BaseModel):
    title: str
    description: str = ""
    
class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    priority: str
    done: bool
    created_at: str
    
@app.post("/tasks")
def add_task(request: TaskCreate):
    task_id = create_task(request.title, request.description)
    return {"id": task_id, "title": request.title, "status": "created"}

@app.get("/tasks")
def list_task():
    return get_all_tasks()


@app.get("/tasks/{task_id}")
def get_one_task(task_id: int):
    one_task = get_task(task_id)
    if one_task is None:
        return {"error": "not found"}
    return one_task


@app.delete("/tasks/{task_id}")
def remove_task(task_id: int):
    delete_task(task_id)
    return {"deleted": True}
    
    
@app.post("/tasks/{task_id}/explain")
async def explain_task(task_id: int):
    task = get_task(task_id) 
    if task is None:
        return {"error": "not found"}
    
    prompt = f""" Объясни простыми слова, что нужно сделать в задаче" {task["title"]}.
    {task["description"]} и пиши на русском"""
    explanation = await call_ollama_async(prompt)
    return {"explanation": explanation }
    
    
