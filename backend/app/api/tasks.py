from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from ..models.task import Task, TaskCreate, TaskRead, TaskUpdate
from ..models.user import User
from ..api.dependencies import SessionDep, CurrentUserDep
from ..events.publisher import event_publisher
from datetime import datetime


router = APIRouter()


@router.get("/", response_model=List[TaskRead])
def get_tasks(
    db: Session = Depends(SessionDep),
    current_user: User = Depends(CurrentUserDep),
    skip: int = 0,
    limit: int = 50,
    status_filter: str = "all"  # all, completed, incomplete
):
    """Get all tasks for the authenticated user."""
    query = select(Task).where(Task.user_id == current_user.id)
    
    if status_filter == "completed":
        query = query.where(Task.completed == True)
    elif status_filter == "incomplete":
        query = query.where(Task.completed == False)
    
    query = query.offset(skip).limit(limit).order_by(Task.created_at.desc())
    
    tasks = db.exec(query).all()
    
    return tasks


@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED)
def create_task(
    task: TaskCreate,
    db: Session = Depends(SessionDep),
    current_user: User = Depends(CurrentUserDep)
):
    """Create a new task for the authenticated user."""
    db_task = Task.model_validate(task)
    db_task.user_id = current_user.id
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    # Publish task created event
    try:
        event_publisher.publish_task_event(
            event_type="TASK_CREATED",
            user_id=current_user.id,
            task_id=db_task.id,
            task_data={
                "description": db_task.description,
                "completed": db_task.completed
            }
        )
    except Exception as e:
        # Log the error but don't fail the task creation
        print(f"Failed to publish task created event: {e}")
    
    return db_task


@router.get("/{task_id}", response_model=TaskRead)
def get_task(
    task_id: int,
    db: Session = Depends(SessionDep),
    current_user: User = Depends(CurrentUserDep)
):
    """Get a specific task by ID."""
    task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    return task


@router.put("/{task_id}", response_model=TaskRead)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    db: Session = Depends(SessionDep),
    current_user: User = Depends(CurrentUserDep)
):
    """Update an existing task."""
    db_task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()
    
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Update fields that were provided
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    db_task.updated_at = datetime.utcnow()
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    # Publish task updated event
    try:
        event_publisher.publish_task_event(
            event_type="TASK_UPDATED",
            user_id=current_user.id,
            task_id=db_task.id,
            task_data={
                "description": db_task.description,
                "completed": db_task.completed
            }
        )
    except Exception as e:
        # Log the error but don't fail the task update
        print(f"Failed to publish task updated event: {e}")
    
    return db_task


@router.patch("/{task_id}", response_model=TaskRead)
def partial_update_task(
    task_id: int,
    task_update: TaskUpdate,
    db: Session = Depends(SessionDep),
    current_user: User = Depends(CurrentUserDep)
):
    """Partially update an existing task."""
    db_task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()
    
    if not db_task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    # Update fields that were provided
    update_data = task_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_task, field, value)
    
    db_task.updated_at = datetime.utcnow()
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    
    # Publish task updated event
    try:
        event_type = "TASK_COMPLETED" if db_task.completed else "TASK_UPDATED"
        event_publisher.publish_task_event(
            event_type=event_type,
            user_id=current_user.id,
            task_id=db_task.id,
            task_data={
                "description": db_task.description,
                "completed": db_task.completed
            }
        )
    except Exception as e:
        # Log the error but don't fail the task update
        print(f"Failed to publish task updated event: {e}")
    
    return db_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = Depends(SessionDep),
    current_user: User = Depends(CurrentUserDep)
):
    """Delete a task."""
    task = db.exec(
        select(Task).where(Task.id == task_id).where(Task.user_id == current_user.id)
    ).first()
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    
    db.delete(task)
    db.commit()
    
    # Publish task deleted event
    try:
        event_publisher.publish_task_event(
            event_type="TASK_DELETED",
            user_id=current_user.id,
            task_id=task.id,
            task_data={
                "description": task.description,
                "completed": task.completed
            }
        )
    except Exception as e:
        # Log the error but don't fail the task deletion
        print(f"Failed to publish task deleted event: {e}")
    
    # 204 No Content should not return any body
