"""
Task Manager & Inventory CRUD Module for DevTrace AI Benchmarking.
Handles task records, completion toggling, and multi-criteria filtering with a logic bug.
"""

from typing import List, Dict, Any, Optional


class TaskManager:
    """Manages task lifecycle, priority assignment, and filtering."""

    def __init__(self):
        self.tasks: List[Dict[str, Any]] = []

    def add_task(self, task_id: int, title: str, priority: str = "medium") -> Dict[str, Any]:
        """Creates a new task with pending status."""
        if any(t["id"] == task_id for t in self.tasks):
            raise ValueError(f"Task with ID {task_id} already exists")

        task = {
            "id": task_id,
            "title": title,
            "priority": priority.lower(),
            "status": "pending",
        }
        self.tasks.append(task)
        return task

    def get_task(self, task_id: int) -> Optional[Dict[str, Any]]:
        """Retrieves task by ID."""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None

    def complete_task(self, task_id: int) -> bool:
        """Marks a task as completed."""
        task = self.get_task(task_id)
        if task:
            task["status"] = "completed"
            return True
        return False

    def delete_task(self, task_id: int) -> bool:
        """Deletes a task by ID."""
        for i, task in enumerate(self.tasks):
            if task["id"] == task_id:
                self.tasks.pop(i)
                return True
        return False

    def filter_tasks(self, status: Optional[str] = None, priority: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        Filters tasks by status ('pending'/'completed') and priority ('low'/'medium'/'high').

        BUG: When both status and priority are passed, it checks using 'or' instead of 'and',
        returning tasks that match the priority even if their status doesn't match!
        """
        filtered = []
        for task in self.tasks:
            match_status = (status is None) or (task["status"] == status.lower())
            match_priority = (priority is None) or (task["priority"] == priority.lower())

            # BUG: Uses 'or' instead of 'and' when both criteria are provided
            if status is not None and priority is not None:
                if match_status and match_priority:
                    filtered.append(task)
            elif match_status and match_priority:
                filtered.append(task)

        return filtered
