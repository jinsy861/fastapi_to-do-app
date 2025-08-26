from datetime import datetime
from typing import List, Optional


# ----- OOP Classes -----

class Task:
    """Represents a Task (Encapsulation + Abstraction)."""
    def __init__(self, title: str, description: str, due_date: Optional[str] = None,
                 category: str = "General", priority: int = 1):
        self.title = title
        self.description = description
        self.due_date = due_date
        self.category = category       # 👈 NEW: category (Work / Personal / Study)
        self.priority = priority
        self.completed = False
        self.created_at = datetime.now()

    def mark_complete(self):
        """Polymorphism: different tasks may complete differently."""
        self.completed = True

    def status(self) -> str:
        return "✅ Completed" if self.completed else "🕒 Pending"


class TaskManager:
    """Manages multiple tasks (Abstraction)."""
    def __init__(self):
        self.tasks: List[Task] = []

    def add_task(self, task: Task):
        self.tasks.append(task)

    def get_tasks(self) -> List[Task]:
        return self.tasks

    def get_tasks_by_category(self, category: str) -> List[Task]:
        """Return all tasks in a given category"""
        return [task for task in self.tasks if task.category.lower() == category.lower()]

    def find_task(self, title: str) -> Optional[Task]:
        for task in self.tasks:
            if task.title == title:
                return task
        return None

    def update_task(self, old_title: str, new_task: Task) -> bool:
        task = self.find_task(old_title)
        if task:
            task.title = new_task.title
            task.description = new_task.description
            task.due_date = new_task.due_date
            task.category = new_task.category
            task.priority = new_task.priority
            return True
        return False

    def delete_task(self, title: str) -> bool:
        task = self.find_task(title)
        if task:
            self.tasks.remove(task)
            return True
        return False
    
    def progress_report(self):
        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task.completed)
        pending = total - completed
        percent = (completed / total * 100) if total > 0 else 0
        return {
            "total": total,
            "completed": completed,
            "pending": pending,
            "percent": round(percent, 2)
        }
