"""
CLI interface for the Task Manager application.
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.task_manager import TaskManager, Priority


def print_banner():
    print("=" * 50)
    print("       📝  Python Task Manager  📝")
    print("=" * 50)


def print_menu():
    print("\n📋 MENU")
    print("-" * 30)
    print("  1. Add Task")
    print("  2. List All Tasks")
    print("  3. List Pending Tasks")
    print("  4. Complete a Task")
    print("  5. Delete a Task")
    print("  6. View Statistics")
    print("  7. Exit")
    print("-" * 30)


def get_priority() -> Priority:
    print("\nSelect Priority:")
    print("  1. Low")
    print("  2. Medium")
    print("  3. High")
    choice = input("Enter choice (1-3) [default=2]: ").strip()
    mapping = {"1": Priority.LOW, "2": Priority.MEDIUM, "3": Priority.HIGH}
    return mapping.get(choice, Priority.MEDIUM)


def add_task(manager: TaskManager):
    print("\n➕ ADD NEW TASK")
    title = input("Title: ").strip()
    if not title:
        print("❌ Title cannot be empty.")
        return
    description = input("Description (optional): ").strip()
    priority = get_priority()
    task = manager.add_task(title, description, priority)
    print(f"\n✅ Task added: {task}")


def list_tasks(manager: TaskManager, pending_only: bool = False):
    label = "PENDING TASKS" if pending_only else "ALL TASKS"
    print(f"\n📋 {label}")
    print("-" * 40)
    tasks = manager.list_tasks(show_completed=not pending_only)
    if not tasks:
        print("  No tasks found.")
    for task in tasks:
        print(f"  {task}")
        if task.description:
            print(f"     └─ {task.description}")


def complete_task(manager: TaskManager):
    list_tasks(manager, pending_only=True)
    try:
        task_id = int(input("\nEnter Task ID to complete: ").strip())
        if manager.complete_task(task_id):
            print(f"✅ Task {task_id} marked as completed!")
        else:
            print("❌ Task not found or already completed.")
    except ValueError:
        print("❌ Invalid ID.")


def delete_task(manager: TaskManager):
    list_tasks(manager)
    try:
        task_id = int(input("\nEnter Task ID to delete: ").strip())
        confirm = input(f"Are you sure you want to delete task {task_id}? (y/n): ").strip().lower()
        if confirm == "y" and manager.delete_task(task_id):
            print(f"🗑️  Task {task_id} deleted.")
        else:
            print("❌ Cancelled or task not found.")
    except ValueError:
        print("❌ Invalid ID.")


def view_stats(manager: TaskManager):
    stats = manager.get_stats()
    print("\n📊 STATISTICS")
    print("-" * 30)
    print(f"  Total Tasks   : {stats['total']}")
    print(f"  Completed     : {stats['completed']}")
    print(f"  Pending       : {stats['pending']}")
    print("\n  By Priority:")
    for priority, count in stats["by_priority"].items():
        print(f"    {priority:8}: {count}")


def main():
    print_banner()
    manager = TaskManager()

    while True:
        print_menu()
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(manager)
        elif choice == "2":
            list_tasks(manager)
        elif choice == "3":
            list_tasks(manager, pending_only=True)
        elif choice == "4":
            complete_task(manager)
        elif choice == "5":
            delete_task(manager)
        elif choice == "6":
            view_stats(manager)
        elif choice == "7":
            print("\n👋 Goodbye!\n")
            break
        else:
            print("❌ Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
