"""
CodSoft Internship - Task 1: To-Do List
A command-line task manager with JSON-based persistent storage.
Run: python task1_todo_list.py
"""

import json
from pathlib import Path
from datetime import datetime

DATA_FILE = Path(__file__).with_name("tasks.json")
DATE_FORMAT = "%Y-%m-%d"


def load_tasks():
    """Load tasks from JSON. Return an empty list if no file exists."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
        return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        print("Warning: Could not read tasks.json. Starting with an empty task list.")
        return []


def save_tasks(tasks):
    """Save tasks safely to JSON."""
    try:
        with DATA_FILE.open("w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"Error saving tasks: {error}")


def next_task_id(tasks):
    return max((task.get("id", 0) for task in tasks), default=0) + 1


def display_tasks(tasks, show_completed=True):
    visible = tasks if show_completed else [t for t in tasks if not t["completed"]]
    if not visible:
        print("\nNo tasks to display.")
        return

    print("\n" + "-" * 78)
    print(f"{'ID':<5}{'Status':<13}{'Priority':<12}{'Due date':<14}Task")
    print("-" * 78)
    for task in visible:
        status = "Completed" if task["completed"] else "Pending"
        due = task.get("due_date") or "-"
        print(f"{task['id']:<5}{status:<13}{task['priority']:<12}{due:<14}{task['title']}")
    print("-" * 78)


def add_task(tasks):
    title = input("Enter task title: ").strip()
    if not title:
        print("Task title cannot be empty.")
        return

    description = input("Description (optional): ").strip()
    priority = input("Priority [Low/Medium/High] (default Medium): ").strip().title() or "Medium"
    if priority not in {"Low", "Medium", "High"}:
        print("Invalid priority. Using Medium.")
        priority = "Medium"

    due_date = input("Due date YYYY-MM-DD (optional): ").strip()
    if due_date:
        try:
            datetime.strptime(due_date, DATE_FORMAT)
        except ValueError:
            print("Invalid date format. Due date left empty.")
            due_date = ""

    tasks.append({
        "id": next_task_id(tasks),
        "title": title,
        "description": description,
        "priority": priority,
        "due_date": due_date,
        "completed": False
    })
    save_tasks(tasks)
    print("Task added successfully.")


def find_task(tasks, task_id):
    return next((task for task in tasks if task["id"] == task_id), None)


def get_task_id():
    try:
        return int(input("Enter task ID: ").strip())
    except ValueError:
        print("Please enter a valid numeric ID.")
        return None


def update_task(tasks):
    task_id = get_task_id()
    if task_id is None:
        return
    task = find_task(tasks, task_id)
    if not task:
        print("Task not found.")
        return

    print("Press Enter to keep the current value.")
    title = input(f"Title [{task['title']}]: ").strip()
    description = input(f"Description [{task['description']}]: ").strip()
    priority = input(f"Priority [{task['priority']}]: ").strip().title()
    due_date = input(f"Due date [{task.get('due_date', '')}]: ").strip()

    if title:
        task["title"] = title
    if description:
        task["description"] = description
    if priority:
        if priority in {"Low", "Medium", "High"}:
            task["priority"] = priority
        else:
            print("Invalid priority; keeping the existing priority.")
    if due_date:
        try:
            datetime.strptime(due_date, DATE_FORMAT)
            task["due_date"] = due_date
        except ValueError:
            print("Invalid date; keeping the existing due date.")

    save_tasks(tasks)
    print("Task updated successfully.")


def mark_completed(tasks):
    task_id = get_task_id()
    if task_id is None:
        return
    task = find_task(tasks, task_id)
    if not task:
        print("Task not found.")
        return
    task["completed"] = not task["completed"]
    save_tasks(tasks)
    state = "completed" if task["completed"] else "pending"
    print(f"Task marked as {state}.")


def delete_task(tasks):
    task_id = get_task_id()
    if task_id is None:
        return
    task = find_task(tasks, task_id)
    if not task:
        print("Task not found.")
        return
    confirm = input(f"Delete '{task['title']}'? [y/N]: ").strip().lower()
    if confirm == "y":
        tasks.remove(task)
        save_tasks(tasks)
        print("Task deleted.")
    else:
        print("Delete cancelled.")


def main():
    tasks = load_tasks()
    while True:
        print("\n========== TO-DO LIST MANAGER ==========")
        print("1. View all tasks")
        print("2. View pending tasks")
        print("3. Add a task")
        print("4. Update a task")
        print("5. Mark/unmark task as completed")
        print("6. Delete a task")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            display_tasks(tasks)
        elif choice == "2":
            display_tasks(tasks, show_completed=False)
        elif choice == "3":
            add_task(tasks)
        elif choice == "4":
            update_task(tasks)
        elif choice == "5":
            mark_completed(tasks)
        elif choice == "6":
            delete_task(tasks)
        elif choice == "0":
            print("Your tasks are saved. Goodbye!")
            break
        else:
            print("Invalid option. Please choose from the menu.")


if __name__ == "__main__":
    main()
