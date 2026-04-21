"""Tests for task manager."""
from app import add_task, complete_task, list_tasks, pending_tasks, tasks

def setup():
    tasks.clear()

def test_add_task():
    setup()
    task = add_task("Buy groceries")
    assert task["id"] == 1
    assert task["title"] == "Buy groceries"
    assert task["done"] == False

def test_complete_task():
    setup()
    add_task("Buy groceries")
    result = complete_task(1)
    assert result["done"] == True

def test_pending_tasks():
    setup()
    add_task("Buy groceries")
    add_task("Write tests")
    complete_task(1)
    pending = pending_tasks()
    assert len(pending) == 1
    assert pending[0]["title"] == "Write tests"

if __name__ == "__main__":
    test_add_task()
    test_complete_task()
    test_pending_tasks()
    print("All tests passed!")
