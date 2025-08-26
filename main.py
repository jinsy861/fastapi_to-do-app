from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from models import Task, TaskManager

app = FastAPI()
templates = Jinja2Templates(directory="templates")

task_manager = TaskManager()

# Home page (Manage Tasks)
@app.get("/")
def home(request: Request):
    progress = task_manager.progress_report()
    return templates.TemplateResponse("index.html", {
        "request": request,
        "tasks": task_manager.tasks,
        "progress": progress
    })

# Add task page
@app.get("/add")
def add_task_page(request: Request):
    return templates.TemplateResponse("add_task.html", {"request": request})

@app.post("/add")
def add_task(
    request: Request,
    title: str = Form(...),
    description: str = Form(""),
    due_date: str = Form(None),
    category: str = Form("General"),   # 👈 changed task_type → category
    priority: int = Form(1)
):
    task = Task(title, description, due_date, category, priority)
    task_manager.add_task(task)
    return RedirectResponse(url="/view", status_code=303)

# View tasks (with optional category filter)
@app.get("/view")
def view_tasks(request: Request, category: str = None):
    if category:
        tasks = task_manager.get_tasks_by_category(category)
    else:
        tasks = task_manager.get_tasks()
    return templates.TemplateResponse("view_task.html", {
        "request": request,
        "tasks": tasks,
        "selected_category": category
    })

# Update task page
@app.get("/update/{title}")
def update_task_page(request: Request, title: str):
    task = task_manager.find_task(title)
    return templates.TemplateResponse("update_task.html", {"request": request, "task": task})

@app.post("/update/{title}")
def update_task(
    request: Request,
    title: str,
    new_title: str = Form(...),
    description: str = Form(""),
    due_date: str = Form(None),
    category: str = Form("General"),   # 👈 changed task_type → category
    priority: int = Form(1)
):
    new_task = Task(new_title, description, due_date, category, priority)
    task_manager.update_task(title, new_task)
    return RedirectResponse(url="/view", status_code=303)

# Delete task
@app.get("/delete/{title}")
def delete_task(title: str):
    task_manager.delete_task(title)
    return RedirectResponse(url="/view", status_code=303)

# Mark complete
@app.get("/complete/{title}")
def complete_task(title: str):
    task = task_manager.find_task(title)
    if task:
        task.mark_complete()
    return RedirectResponse(url="/view", status_code=303)
