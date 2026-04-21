"""Simple task manager app."""

tasks = []

def add_task(title):
    task = {"id": len(tasks) + 1, "title": title, "done": False}
    tasks.append(task)
    return task

def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return task
    return None

def list_tasks():
    return tasks

def pending_tasks():
    return [t for t in tasks if not t["done"]]
