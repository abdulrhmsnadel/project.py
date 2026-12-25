import pytest
from project import add_task, complete_task, delete_task, format_tasks


def test_add_task():
    tasks = []
    item = add_task(tasks, " Study Python ")
    assert len(tasks) == 1
    assert item == {"task": "Study Python", "complete": False}

    with pytest.raises(ValueError):
        add_task(tasks, "   ")


def test_complete_task():
    tasks = [
        {"task": "Task 1", "complete": False},
        {"task": "Task 2", "complete": False},
    ]
    done = complete_task(tasks, 2)
    assert done["complete"] is True
    assert tasks[1]["complete"] is True

    with pytest.raises(IndexError):
        complete_task(tasks, 0)


def test_delete_task():
    tasks = [{"task": "Task 1", "complete": False}]
    removed = delete_task(tasks, 1)
    assert removed["task"] == "Task 1"
    assert tasks == []

    with pytest.raises(IndexError):
        delete_task(tasks, 1)


def test_format_tasks():
    assert format_tasks([]) == "No tasks yet."
    output = format_tasks([{"task": "Read", "complete": True}])
    assert "1. Read ✔️" in output
    assert "Progress: 1/1 completed" in output
