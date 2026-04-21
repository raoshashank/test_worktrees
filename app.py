"""Simple task manager app."""

tasks = []

def add_task(title, priority="normal"):
    task = {"id": len(tasks) + 1, "title": title, "done": False, "priority": priority}
    tasks.append(task)
    return task

def high_priority_tasks():
    return [t for t in tasks if t.get("priority") == "high" and not t["done"]]

def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            return task
    raise ValueError(f"Task not found: {task_id}")

def list_tasks():
    return tasks

def pending_tasks():
    return [t for t in tasks if not t["done"]]
