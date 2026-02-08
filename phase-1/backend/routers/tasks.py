from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session, select
from typing import List
from datetime import datetime

from models import Task, User, create_db_and_tables, get_session
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from backend.auth import verify_jwt_token  # Using existing jwt-verify-skill approach

router = APIRouter(prefix="/api/v1/users/{user_id}/todos", tags=["todos"])

# Pydantic models for request/response
from pydantic import BaseModel
from typing import Optional


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None


class TaskRead(TaskCreate):
    id: int
    status: str  # "active" or "completed"
    user_id: str
    created_at: datetime
    updated_at: datetime


class TaskStatusUpdate(BaseModel):
    status: str  # "active" or "completed"


@router.get("/", response_model=List[TaskRead])
def get_tasks(
    user_id: str,
    request: Request,
    db: Session = Depends(get_session)
):
    """
    List all tasks for the authenticated user.
    Filters tasks by the authenticated user_id.
    """
    # Get the authenticated user_id from request state (set by middleware)
    authenticated_user_id = getattr(request.state, 'user_id', None)

    # Verify that the path user_id matches the token's user_id
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot access other users' tasks"
        )

    # Query tasks for the authenticated user
    statement = select(Task).where(Task.user_id == user_id)
    tasks = db.exec(statement).all()

    # Convert Task objects to TaskRead objects with proper status field
    task_reads = []
    for task in tasks:
        task_read = TaskRead(
            id=task.id,
            title=task.title,
            description=task.description,
            status="completed" if task.completed else "active",
            user_id=task.user_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        task_reads.append(task_read)

    return task_reads


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    user_id: str,
    task_data: TaskCreate,
    request: Request,
    db: Session = Depends(get_session)
):
    """
    Create a new task for the authenticated user.
    """
    # Get the authenticated user_id from request state (set by middleware)
    authenticated_user_id = getattr(request.state, 'user_id', None)

    # Verify that the path user_id matches the token's user_id
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot create tasks for other users"
        )

    # Create new task
    task = Task(
        title=task_data.title,
        description=task_data.description,
        user_id=user_id,
        completed=False  # Default to not completed (active)
    )

    db.add(task)
    db.commit()
    db.refresh(task)

    # Convert to TaskRead with proper status field
    task_read = TaskRead(
        id=task.id,
        title=task.title,
        description=task.description,
        status="active",  # New tasks are active by default
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )

    return task_read


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    user_id: str,
    task_id: int,
    request: Request,
    db: Session = Depends(get_session)
):
    """
    Get details of a specific task.
    """
    # Get the authenticated user_id from request state (set by middleware)
    authenticated_user_id = getattr(request.state, 'user_id', None)

    # Verify that the path user_id matches the token's user_id
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot access other users' tasks"
        )

    # Query for the specific task
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = db.exec(statement).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Convert to TaskRead with proper status field
    task_read = TaskRead(
        id=task.id,
        title=task.title,
        description=task.description,
        status="completed" if task.completed else "active",
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )

    return task_read


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    user_id: str,
    task_id: int,
    task_update: TaskUpdate,
    request: Request,
    db: Session = Depends(get_session)
):
    """
    Update a specific task with partial or full updates.
    """
    # Get the authenticated user_id from request state (set by middleware)
    authenticated_user_id = getattr(request.state, 'user_id', None)

    # Verify that the path user_id matches the token's user_id
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot update other users' tasks"
        )

    # Query for the specific task
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = db.exec(statement).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Update task fields if provided
    if task_update.title is not None:
        task.title = task_update.title
    if task_update.description is not None:
        task.description = task_update.description

    task.updated_at = datetime.now()

    db.add(task)
    db.commit()
    db.refresh(task)

    # Convert to TaskRead with proper status field
    task_read = TaskRead(
        id=task.id,
        title=task.title,
        description=task.description,
        status="completed" if task.completed else "active",
        user_id=task.user_id,
        created_at=task.created_at,
        updated_at=task.updated_at
    )

    return task_read


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    user_id: str,
    task_id: int,
    request: Request,
    db: Session = Depends(get_session)
):
    """
    Delete a specific task.
    """
    # Get the authenticated user_id from request state (set by middleware)
    authenticated_user_id = getattr(request.state, 'user_id', None)

    # Verify that the path user_id matches the token's user_id
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot delete other users' tasks"
        )

    # Query for the specific task
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = db.exec(statement).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    db.delete(task)
    db.commit()

    return


@router.patch("/{task_id}/status", response_model=TaskRead)
def update_task_status(
    user_id: str,
    task_id: int,
    task_update: TaskStatusUpdate,
    request: Request,
    db: Session = Depends(get_session)
):
    """
    Update the status of a task (active/completed).
    """
    # Get the authenticated user_id from request state (set by middleware)
    authenticated_user_id = getattr(request.state, 'user_id', None)

    # Verify that the path user_id matches the token's user_id
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied: Cannot modify other users' tasks"
        )

    # Query for the specific task
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    task = db.exec(statement).first()

    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found or does not belong to user"
        )

    # Update the completed status based on the request
    if task_update.status == "completed":
        task.completed = True
    elif task_update.status == "active":
        task.completed = False
    else:
        raise HTTPException(
            status_code=status.HTTP_400,
            detail="Status must be either 'active' or 'completed'"
        )

    task.updated_at = datetime.now()

    db.add(task)
    db.commit()
    db.refresh(task)

    return task