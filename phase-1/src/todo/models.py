"""
Data models for the Todo application
"""
from dataclasses import dataclass
from datetime import datetime
from enum import Enum


class TaskStatus(Enum):
    """Status of a task"""
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """Represents a single todo task"""
    id: int
    description: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    @property
    def status(self) -> TaskStatus:
        """Get the status as an enum"""
        return TaskStatus.COMPLETED if self.completed else TaskStatus.PENDING

    def mark_complete(self):
        """Mark the task as complete"""
        self.completed = True

    def mark_incomplete(self):
        """Mark the task as incomplete"""
        self.completed = False