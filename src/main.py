"""Interactive CLI Todo Application."""

import sys
import os
from typing import Optional
from tabulate import tabulate

# Add the src directory to the path to allow imports
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from manager import TodoManager


def get_user_input(prompt: str) -> str:
    """Get input from user, handling EOF and KeyboardInterrupt gracefully."""
    try:
        return input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
        sys.exit(0)


def display_menu():
    """Display the main menu options."""
    print("\n" + "="*40)
    print("CLI Todo Application")
    print("="*40)
    print("1) Add Task")
    print("2) Update Task")
    print("3) List Tasks")
    print("4) Toggle Task Complete")
    print("5) Delete Task")
    print("6) Exit")
    print("="*40)


def add_task(manager: TodoManager):
    """Handle adding a new task."""
    print("\n--- Add New Task ---")
    title = get_user_input("Enter task title: ")
    if not title:
        print("Task title cannot be empty!")
        return

    description = get_user_input("Enter task description (optional, press Enter to skip): ")
    if not description:
        description = None

    try:
        task_id = manager.add_task(title, description)
        print(f"Task added successfully! ID: {task_id}")
    except ValueError as e:
        print(f"Error: {e}")


def update_task(manager: TodoManager):
    """Handle updating an existing task."""
    print("\n--- Update Task ---")
    if not manager.list_tasks():
        print("No tasks available to update!")
        return

    list_tasks(manager)  # Show current tasks

    task_id_str = get_user_input("Enter task ID to update: ")
    try:
        task_id = int(task_id_str)
    except ValueError:
        print("Invalid task ID! Please enter a number.")
        return

    # Check if task exists
    tasks = [t for t in manager.list_tasks() if t.id == task_id]
    if not tasks:
        print(f"No task found with ID {task_id}")
        return

    current_task = tasks[0]
    print(f"Current title: {current_task.title}")
    new_title = get_user_input("Enter new title (or press Enter to keep current): ")
    if not new_title:
        new_title = current_task.title

    print(f"Current description: {current_task.description or 'None'}")
    new_description = get_user_input("Enter new description (or press Enter to keep current): ")
    if not new_description:
        new_description = current_task.description

    success = manager.update_task(task_id, new_title, new_description)
    if success:
        print(f"Task {task_id} updated successfully!")
    else:
        print(f"Failed to update task {task_id}")


def list_tasks(manager: TodoManager):
    """Display all tasks using tabulate."""
    print("\n--- Task List ---")
    tasks = manager.list_tasks()

    if not tasks:
        print("No tasks found!")
        return

    # Prepare data for tabulate
    table_data = []
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        description = task.description if task.description else ""
        table_data.append([task.id, task.title, description, status])

    headers = ["ID", "Title", "Description", "Status"]
    print(tabulate(table_data, headers=headers, tablefmt="grid"))


def toggle_task(manager: TodoManager):
    """Handle toggling task completion status."""
    print("\n--- Toggle Task Status ---")
    if not manager.list_tasks():
        print("No tasks available to toggle!")
        return

    list_tasks(manager)  # Show current tasks

    task_id_str = get_user_input("Enter task ID to toggle: ")
    try:
        task_id = int(task_id_str)
    except ValueError:
        print("Invalid task ID! Please enter a number.")
        return

    status = manager.toggle_task(task_id)
    if status is not None:
        status_text = "completed" if status else "incomplete"
        print(f"Task {task_id} marked as {status_text}!")
    else:
        print(f"No task found with ID {task_id}")


def delete_task(manager: TodoManager):
    """Handle deleting a task."""
    print("\n--- Delete Task ---")
    if not manager.list_tasks():
        print("No tasks available to delete!")
        return

    list_tasks(manager)  # Show current tasks

    task_id_str = get_user_input("Enter task ID to delete: ")
    try:
        task_id = int(task_id_str)
    except ValueError:
        print("Invalid task ID! Please enter a number.")
        return

    success = manager.delete_task(task_id)
    if success:
        print(f"Task {task_id} deleted successfully!")
    else:
        print(f"No task found with ID {task_id}")


def main():
    """Main application loop."""
    manager = TodoManager()

    print("Welcome to the CLI Todo Application!")

    while True:
        display_menu()
        choice = get_user_input("Select an option (1-6): ")

        if choice == "1":
            add_task(manager)
        elif choice == "2":
            update_task(manager)
        elif choice == "3":
            list_tasks(manager)
        elif choice == "4":
            toggle_task(manager)
        elif choice == "5":
            delete_task(manager)
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid option! Please select 1-6.")


if __name__ == "__main__":
    main()