"""
Test suite for TaskManager CRUD module.
3 tests pass, 1 test fails due to the filter logic bug in filter_tasks.
"""

from benchmarks.task_manager.manager import TaskManager


def test_add_and_get_task():
    manager = TaskManager()
    task = manager.add_task(1, "Setup Database", priority="high")
    assert task["status"] == "pending"
    assert manager.get_task(1) is not None


def test_complete_task():
    manager = TaskManager()
    manager.add_task(2, "Write Documentation", priority="medium")
    assert manager.complete_task(2) is True
    assert manager.get_task(2)["status"] == "completed"


def test_delete_task():
    manager = TaskManager()
    manager.add_task(3, "Deploy to Staging", priority="low")
    assert manager.delete_task(3) is True
    assert manager.get_task(3) is None


def test_filter_by_status_and_priority():
    manager = TaskManager()
    manager.add_task(101, "Fix Bug A", priority="high")       # pending, high
    manager.add_task(102, "Review PR", priority="high")        # pending, high
    manager.add_task(103, "Release Notes", priority="low")     # pending, low
    manager.complete_task(101)                                 # completed, high

    # Query: only COMPLETED tasks that are HIGH priority
    # Expected: only task 101 should be returned (1 task)
    # Actual bug: returns all high priority tasks (101, 102) due to 'or' logic!
    results = manager.filter_tasks(status="completed", priority="high")
    assert len(results) == 1
    assert results[0]["id"] == 101
