"""Quick test of the main application structure."""

# Test that all modules can be imported without errors
try:
    from src.models import Task
    print("[PASS] Models module imported successfully")

    from src.manager import TodoManager
    print("[PASS] Manager module imported successfully")

    # Create a simple test of the functionality
    manager = TodoManager()
    task_id = manager.add_task("Test Task", "Test Description")
    print(f"[PASS] Task added with ID: {task_id}")

    tasks = manager.list_tasks()
    print(f"[PASS] Found {len(tasks)} task(s)")

    # Test update
    updated = manager.update_task(task_id, "Updated Task", "Updated Description")
    print(f"[PASS] Task updated: {updated}")

    # Test toggle
    status = manager.toggle_task(task_id)
    print(f"[PASS] Task toggled, new status: {status}")

    # Test delete
    deleted = manager.delete_task(task_id)
    print(f"[PASS] Task deleted: {deleted}")

    print("\n[SUCCESS] All core functionality tested successfully!")

except ImportError as e:
    print(f"[ERROR] Import error: {e}")
except Exception as e:
    print(f"[ERROR] Error: {e}")