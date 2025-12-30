"""Tests for the CLI Todo Application."""

import sys
import os
# Add src directory to path so we can import modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from src.models import Task
from src.manager import TodoManager


def test_task_creation():
    """Test Task dataclass creation."""
    task = Task(id=1, title="Test Task", description="Test Description", completed=False)
    assert task.id == 1
    assert task.title == "Test Task"
    assert task.description == "Test Description"
    assert task.completed is False


def test_todo_manager_initialization():
    """Test TodoManager initialization."""
    manager = TodoManager()
    assert manager.tasks == []
    assert manager._next_id == 1


def test_add_task():
    """Test adding a task."""
    manager = TodoManager()
    task_id = manager.add_task("Test Task", "Test Description")

    assert task_id == 1
    assert len(manager.tasks) == 1
    assert manager.tasks[0].id == 1
    assert manager.tasks[0].title == "Test Task"
    assert manager.tasks[0].description == "Test Description"
    assert manager.tasks[0].completed is False


def test_add_task_required_title():
    """Test that adding a task requires a title."""
    manager = TodoManager()
    try:
        manager.add_task("")
        assert False, "Should raise ValueError for empty title"
    except ValueError:
        pass  # Expected


def test_list_tasks():
    """Test listing tasks."""
    manager = TodoManager()
    manager.add_task("Task 1", "Description 1")
    manager.add_task("Task 2", "Description 2")

    tasks = manager.list_tasks()
    assert len(tasks) == 2
    assert tasks[0].title == "Task 1"
    assert tasks[1].title == "Task 2"


def test_update_task():
    """Test updating a task."""
    manager = TodoManager()
    task_id = manager.add_task("Old Title", "Old Description")

    success = manager.update_task(task_id, "New Title", "New Description")
    assert success is True

    updated_task = manager.tasks[0]
    assert updated_task.title == "New Title"
    assert updated_task.description == "New Description"


def test_update_task_not_found():
    """Test updating a non-existent task."""
    manager = TodoManager()
    success = manager.update_task(999, "New Title", "New Description")
    assert success is False


def test_toggle_task():
    """Test toggling task completion."""
    manager = TodoManager()
    task_id = manager.add_task("Test Task")

    # Initially should be False
    assert manager.tasks[0].completed is False

    # Toggle to True
    status = manager.toggle_task(task_id)
    assert status is True
    assert manager.tasks[0].completed is True

    # Toggle back to False
    status = manager.toggle_task(task_id)
    assert status is False
    assert manager.tasks[0].completed is False


def test_toggle_task_not_found():
    """Test toggling a non-existent task."""
    manager = TodoManager()
    status = manager.toggle_task(999)
    assert status is None


def test_delete_task():
    """Test deleting a task."""
    manager = TodoManager()
    task_id = manager.add_task("Test Task")

    success = manager.delete_task(task_id)
    assert success is True
    assert len(manager.tasks) == 0


def test_delete_task_not_found():
    """Test deleting a non-existent task."""
    manager = TodoManager()
    success = manager.delete_task(999)
    assert success is False


if __name__ == "__main__":
    # Run tests
    test_task_creation()
    test_todo_manager_initialization()
    test_add_task()
    test_add_task_required_title()
    test_list_tasks()
    test_update_task()
    test_update_task_not_found()
    test_toggle_task()
    test_toggle_task_not_found()
    test_delete_task()
    test_delete_task_not_found()
    print("All tests passed!")