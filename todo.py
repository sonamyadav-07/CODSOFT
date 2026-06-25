"""
Smart To-Do List Manager
------------------------
A simple command-line task manager with priority levels, due dates,
and persistent storage using a JSON file.

Author: <your name here>
"""

import json
import os
from datetime import datetime

DATA_FILE = "tasks_data.json"


class Task:
    """Represents a single task with all its details."""

    def __init__(self, title, priority="Medium", due_date=None, done=False):
        self.title = title
        self.priority = priority
        self.due_date = due_date
        self.done = done
        self.created_on = datetime.now().strftime("%d-%m-%Y %H:%M")

    def to_dict(self):
        return {
            "title": self.title,
            "priority": self.priority,
            "due_date": self.due_date,
            "done": self.done,
            "created_on": self.created_on,
        }

    @staticmethod
    def from_dict(data):
        task = Task(data["title"], data["priority"], data["due_date"], data["done"])
        task.created_on = data.get("created_on", "")
        return task


class TodoManager:
    """Handles all operations - add, remove, update, save, load."""

    def __init__(self):
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    raw_data = json.load(f)
                    self.tasks = [Task.from_dict(t) for t in raw_data]
            except (json.JSONDecodeError, FileNotFoundError):
                self.tasks = []
        else:
            self.tasks = []

    def save_tasks(self):
        with open(DATA_FILE, "w") as f:
            json.dump([t.to_dict() for t in self.tasks], f, indent=4)

    def add_task(self, title, priority, due_date):
        new_task = Task(title, priority, due_date)
        self.tasks.append(new_task)
        self.save_tasks()
        print(f"\n✅ Task '{title}' added successfully!\n")

    def view_tasks(self, filter_status=None):
        if not self.tasks:
            print("\n📭 No tasks found. Add something to your list!\n")
            return

        print("\n" + "=" * 60)
        print(f"{'No.':<5}{'Title':<20}{'Priority':<10}{'Due Date':<12}{'Status'}")
        print("=" * 60)

        for index, task in enumerate(self.tasks, start=1):
            if filter_status == "pending" and task.done:
                continue
            if filter_status == "done" and not task.done:
                continue

            status = "✔ Done" if task.done else "⏳ Pending"
            due = task.due_date if task.due_date else "-"
            print(f"{index:<5}{task.title:<20}{task.priority:<10}{due:<12}{status}")

        print("=" * 60 + "\n")

    def mark_done(self, index):
        if 1 <= index <= len(self.tasks):
            self.tasks[index - 1].done = True
            self.save_tasks()
            print(f"\n🎉 Task marked as completed!\n")
        else:
            print("\n⚠ Invalid task number.\n")

    def delete_task(self, index):
        if 1 <= index <= len(self.tasks):
            removed = self.tasks.pop(index - 1)
            self.save_tasks()
            print(f"\n🗑 Task '{removed.title}' deleted.\n")
        else:
            print("\n⚠ Invalid task number.\n")

    def search_task(self, keyword):
        results = [t for t in self.tasks if keyword.lower() in t.title.lower()]
        if results:
            print(f"\n🔍 Found {len(results)} matching task(s):")
            for t in results:
                print(f" - {t.title} [{t.priority}] {'(Done)' if t.done else ''}")
            print()
        else:
            print("\n❌ No matching tasks found.\n")


def show_menu():
    print("""
========== SMART TO-DO LIST ==========
1. Add New Task
2. View All Tasks
3. View Pending Tasks
4. View Completed Tasks
5. Mark Task as Done
6. Delete Task
7. Search Task
8. Exit
========================================
""")


def main():
    manager = TodoManager()

    while True:
        show_menu()
        choice = input("Enter your choice (1-8): ").strip()

        if choice == "1":
            title = input("Enter task title: ").strip()
            priority = input("Priority (High/Medium/Low): ").strip().capitalize()
            due_date = input("Due date (DD-MM-YYYY) or leave blank: ").strip()
            if title:
                manager.add_task(title, priority or "Medium", due_date or None)
            else:
                print("\n⚠ Task title cannot be empty.\n")

        elif choice == "2":
            manager.view_tasks()

        elif choice == "3":
            manager.view_tasks(filter_status="pending")

        elif choice == "4":
            manager.view_tasks(filter_status="done")

        elif choice == "5":
            manager.view_tasks()
            try:
                idx = int(input("Enter task number to mark as done: "))
                manager.mark_done(idx)
            except ValueError:
                print("\n⚠ Please enter a valid number.\n")

        elif choice == "6":
            manager.view_tasks()
            try:
                idx = int(input("Enter task number to delete: "))
                manager.delete_task(idx)
            except ValueError:
                print("\n⚠ Please enter a valid number.\n")

        elif choice == "7":
            keyword = input("Enter keyword to search: ").strip()
            manager.search_task(keyword)

        elif choice == "8":
            print("\n👋 Exiting Smart To-Do List. Have a productive day!\n")
            break

        else:
            print("\n⚠ Invalid choice, please select between 1-8.\n")


if __name__ == "__main__":
    main()