import json
from pathlib import Path

from factory import TaskFactory
from models import User


class StorageManager:
    _instance = None

    def __new__(cls, filename="tasks.json"):
        if cls._instance is None:
            cls._instance = super(StorageManager, cls).__new__(cls)
            cls._instance.filename = filename
        return cls._instance

    def save_users(self, users):
        data = [user.to_dict() for user in users.values()]
        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_users(self):
        path = Path(self.filename)
        if not path.exists():
            return {}

        with open(self.filename, "r", encoding="utf-8") as file:
            data = json.load(file)

        users = {}
        for user_data in data:
            user = User(user_data["username"])

            for task_data in user_data["tasks"]:
                task_type = "personal"
                if task_data["type"] == "WorkTask":
                    task_type = "work"

                task = TaskFactory.create_task(
                    task_type,
                    task_data["title"],
                    task_data["due_date"],
                    task_data["owner"],
                )

                if task_data["completed"]:
                    task.mark_completed()

                user.add_task(task)

            users[user.username] = user

        return users
    