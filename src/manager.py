"""Business logic manager for the CLI Todo Application."""

import sys
import os
from typing import List, Optional

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from models import Task


class TodoManager:
    """Manages todo tasks in memory."""

    def __init__(self):
        """Initialize the todo manager with an empty task list."""
        self.tasks: List[Task] = []
        self._next_id = 1

    def add_task(self, title: str, description: Optional[str] = None) -> int:
        """Add a new task and return its ID.

        Args:
            title: The task title
            description: Optional task description

        Returns:
            The ID of the newly created task

        Raises:
            ValueError: If title is empty
        """
        if not title.strip():
            raise ValueError("Task title cannot be empty")

        task = Task(
            id=self._next_id,
            title=title.strip(),
            description=description.strip() if description else None,
            completed=False
        )

        self.tasks.append(task)
        task_id = self._next_id
        self._next_id += 1

        return task_id

    def list_tasks(self) -> List[Task]:
        """Return all tasks.

        Returns:
            List of all tasks
        """
        return self.tasks.copy()

    def update_task(self, task_id: int, title: str, description: Optional[str] = None) -> bool:
        """Update an existing task.

        Args:
            task_id: ID of the task to update
            title: New task title
            description: New task description (optional)

        Returns:
            True if task was updated, False if task not found
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                if not title.strip():
                    raise ValueError("Task title cannot be empty")

                self.tasks[i] = Task(
                    id=task.id,
                    title=title.strip(),
                    description=description.strip() if description else None,
                    completed=task.completed
                )
                return True
        return False

    def toggle_task(self, task_id: int) -> Optional[bool]:
        """Toggle the completion status of a task.

        Args:
            task_id: ID of the task to toggle

        Returns:
            New completion status if task was found, None otherwise
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                self.tasks[i] = Task(
                    id=task.id,
                    title=task.title,
                    description=task.description,
                    completed=not task.completed
                )
                return self.tasks[i].completed
        return None

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID.

        Args:
            task_id: ID of the task to delete

        Returns:
            True if task was deleted, False if task not found
        """
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        return False