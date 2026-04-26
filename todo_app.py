from datetime import datetime

from factory import TaskFactory
from models import User
from notification import NotificationService
from storage import StorageManager

class TodoApp:
    def __init__(self):
        self.storage = StorageManager()
        self.users = self.storage.load_users()

    def add_user(self, username: str):
        if username not in self.users:
            self.users[username] = User(username)
            self.storage.save_users(self.users)
            return True
        return False

    def add_task(self, username: str, task_type: str, title: str, due_date: str):
        """Add a task for a user and save changes to storage."""
        datetime.strptime(due_date, "%Y-%m-%d")

        if username not in self.users:
            self.add_user(username)

        task = TaskFactory.create_task(task_type, title, due_date, username)
        self.users[username].add_task(task)
        self.storage.save_users(self.users)

    def remove_task(self, username: str, title: str):
        if username not in self.users:
            return False

        result = self.users[username].remove_task(title)
        self.storage.save_users(self.users)
        return result

    def print_tasks(self):
        if not self.users:
            print("No users or tasks found.")
            return

        for username, user in self.users.items():
            print(f"\nUser: {username}")

            if not user.tasks:
                print("  No tasks.")

            for task in user.tasks:
                status = "Done" if task.completed else "Not done"
                print(
                    f"  - {task.title} | {task.due_date} | "
                    f"{status} | {task.__class__.__name__}"
                )

    def print_reminders(self):
        found = False

        for user in self.users.values():
            for task in user.get_due_today_tasks():
                found = True
                print(task.get_reminder_message())

        if not found:
            print("No tasks are due today.")

    def send_today_notifications(self):
        for user in self.users.values():
            for task in user.get_due_today_tasks():
                NotificationService.send(task)

    def run(self):
        while True:
            print("\n--- TO-DO-LIST SYSTEM ---")
            print("1. Add user")
            print("2. Add task")
            print("3. Remove task")
            print("4. Print all tasks")
            print("5. Print today's reminders")
            print("6. Send today's notifications")
            print("7. Exit")

            choice = input("Choose an option: ")

            if choice == "1":
                username = input("Username: ")

                if self.add_user(username):
                    print("User added.")
                else:
                    print("User already exists.")

            elif choice == "2":
                username = input("Username: ")
                task_type = input("Task type (personal/work): ")
                title = input("Task title: ")
                due_date = input("Due date (YYYY-MM-DD): ")

                self.add_task(username, task_type, title, due_date)
                print("Task added.")

            elif choice == "3":
                username = input("Username: ")
                title = input("Task title to remove: ")

                if self.remove_task(username, title):
                    print("Task removed.")
                else:
                    print("Task not found.")

            elif choice == "4":
                self.print_tasks()

            elif choice == "5":
                self.print_reminders()

            elif choice == "6":
                self.send_today_notifications()

            elif choice == "7":
                print("Goodbye!")
                break

            else:
                print("Invalid option.")
                