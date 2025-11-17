# todo.py
# Simple persistent console-based to-do list
# Stores tasks in "tasks.txt" in the same directory.

import os

TASKS_FILE = "tasks.txt"

def load_tasks():
    """Load tasks from TASKS_FILE. Returns a list of strings."""
    tasks = []
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r", encoding="utf-8") as f:
            # strip trailing newline and ignore blank lines
            tasks = [line.rstrip("\n") for line in f if line.strip()]
    return tasks

def save_tasks(tasks):
    """Save tasks (list of strings) to TASKS_FILE."""
    with open(TASKS_FILE, "w", encoding="utf-8") as f:
        for t in tasks:
            f.write(t + "\n")

def view_tasks(tasks):
    """Print numbered list of tasks."""
    if not tasks:
        print("\nNo tasks yet. Add some! ✅\n")
        return
    print("\nYour tasks:")
    for i, task in enumerate(tasks, start=1):
        print(f"  {i}. {task}")
    print()  # blank line

def add_task(tasks):
    """Prompt user to add a new task and append to list."""
    new = input("Enter new task (or blank to cancel): ").strip()
    if not new:
        print("Add cancelled.")
        return
    tasks.append(new)
    save_tasks(tasks)
    print(f"Added: {new!r}")

def remove_task(tasks):
    """Remove a task by number or by exact text match."""
    if not tasks:
        print("No tasks to remove.")
        return

    view_tasks(tasks)
    choice = input("Remove by (n)umber or (t)ext? [n/t]: ").strip().lower()
    if choice == "n" or choice == "":
        idx_str = input("Enter task number to remove (or blank to cancel): ").strip()
        if not idx_str:
            print("Remove cancelled.")
            return
        if not idx_str.isdigit():
            print("Please enter a valid number.")
            return
        idx = int(idx_str)
        if 1 <= idx <= len(tasks):
            removed = tasks.pop(idx - 1)
            save_tasks(tasks)
            print(f"Removed: {removed!r}")
        else:
            print("Task number out of range.")
    elif choice == "t":
        txt = input("Enter the exact text of task to remove (or blank to cancel): ").strip()
        if not txt:
            print("Remove cancelled.")
            return
        # remove first exact match
        try:
            tasks.remove(txt)
            save_tasks(tasks)
            print(f"Removed: {txt!r}")
        except ValueError:
            print("No task with that exact text found.")
    else:
        print("Invalid choice. Cancelled.")

def clear_all(tasks):
    """Clear all tasks with confirmation."""
    confirm = input("Are you sure you want to delete ALL tasks? [y/N]: ").strip().lower()
    if confirm == "y":
        tasks.clear()
        save_tasks(tasks)
        print("All tasks removed.")
    else:
        print("Cancelled.")

def main():
    tasks = load_tasks()
    menu = (
        "\n--- To-Do List ---\n"
        "1. View tasks\n"
        "2. Add task\n"
        "3. Remove task\n"
        "4. Clear all tasks\n"
        "5. Exit\n"
    )
    while True:
        print(menu)
        choice = input("Choose an option (1-5): ").strip()
        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            clear_all(tasks)
        elif choice == "5":
            print("Goodbye — tasks saved. 👋")
            break
        else:
            print("Invalid option. Please enter 1-5.")

if __name__ == "__main__":
    main()
