"""Demo script to show the CLI Todo Application functionality."""

import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from manager import TodoManager

def demo():
    print("=== CLI Todo Application Demo ===\n")

    # Create manager instance
    manager = TodoManager()

    # Demo: Add tasks
    print("1. Adding tasks:")
    task_id_1 = manager.add_task("Buy groceries", "Milk, eggs, bread")
    print(f"   Added task: ID {task_id_1} - Buy groceries")

    task_id_2 = manager.add_task("Finish report", "Complete the quarterly report")
    print(f"   Added task: ID {task_id_2} - Finish report")

    task_id_3 = manager.add_task("Call dentist", "Schedule appointment")
    print(f"   Added task: ID {task_id_3} - Call dentist")

    print()

    # Demo: List tasks
    print("2. Listing all tasks:")
    tasks = manager.list_tasks()
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        desc = task.description if task.description else ""
        print(f"   {task.id}) {status} {task.title} - {desc}")

    print()

    # Demo: Toggle task completion
    print("3. Toggling task completion:")
    print(f"   Toggling task {task_id_1} completion status...")
    new_status = manager.toggle_task(task_id_1)
    print(f"   Task {task_id_1} is now {'completed' if new_status else 'incomplete'}")

    print()

    # Demo: Update task
    print("4. Updating a task:")
    success = manager.update_task(task_id_2, "Complete final report", "Finish and submit the quarterly report by Friday")
    if success:
        print(f"   Updated task {task_id_2}")

    print()

    # Demo: List tasks again to see changes
    print("5. Current task list after updates:")
    tasks = manager.list_tasks()
    for task in tasks:
        status = "[X]" if task.completed else "[ ]"
        desc = task.description if task.description else ""
        print(f"   {task.id}) {status} {task.title} - {desc}")

    print()

    # Demo: Delete a task
    print("6. Deleting a task:")
    success = manager.delete_task(task_id_3)
    if success:
        print(f"   Deleted task {task_id_3}")

    print()

    # Final list
    print("7. Final task list:")
    tasks = manager.list_tasks()
    if tasks:
        for task in tasks:
            status = "[X]" if task.completed else "[ ]"
            desc = task.description if task.description else ""
            print(f"   {task.id}) {status} {task.title} - {desc}")
    else:
        print("   No tasks remaining")

    print("\nDemo completed!")

if __name__ == "__main__":
    demo()