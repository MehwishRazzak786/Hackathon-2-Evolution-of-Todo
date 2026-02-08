"""
Service layer for the Todo application
"""
from typing import Dict, List, Optional
from datetime import datetime
from .models import Task, TaskStatus


class TodoListService:
    """Service class for managing todo tasks in memory"""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, description: str) -> int:
        """Add a new task and return its ID"""
        if not description.strip():
            raise ValueError("Task description cannot be empty")

        task_id = self.next_id
        task = Task(
            id=task_id,
            description=description.strip(),
            created_at=datetime.now()
        )
        self.tasks[task_id] = task
        self.next_id += 1
        return task_id

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID"""
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return list(self.tasks.values())

    def update_task(self, task_id: int, description: str) -> bool:
        """Update a task's description"""
        if task_id not in self.tasks:
            return False

        if not description.strip():
            raise ValueError("Task description cannot be empty")

        self.tasks[task_id].description = description.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        if task_id not in self.tasks:
            return False

        del self.tasks[task_id]
        return True

    def complete_task(self, task_id: int, completed: bool = True) -> bool:
        """Mark a task as complete or incomplete"""
        if task_id not in self.tasks:
            return False

        if completed:
            self.tasks[task_id].mark_complete()
        else:
            self.tasks[task_id].mark_incomplete()

        return True

    def get_next_id(self) -> int:
        """Get the next available task ID"""
        return self.next_id