from abc import ABC, abstractmethod
from datetime import date


class TaskBase(ABC):
    """Abstract base class for all task types"""

    def __init__(self, title: str, due_date: str, owner: str):
        self._title = title
        self._due_date = due_date
        self._owner = owner
        self._completed = False

    @property
    def title(self):
        return self._title

    @property
    def due_date(self):
        return self._due_date

    @property
    def owner(self):
        return self._owner

    @property
    def completed(self):
        return self._completed

    def mark_completed(self):
        self._completed = True

    @abstractmethod
    def get_reminder_message(self):
        pass

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "title": self.title,
            "due_date": self.due_date,
            "owner": self.owner,
            "completed": self.completed,
        }


class PersonalTask(TaskBase):
    """Represents a personal task."""

    def get_reminder_message(self):
        return f"Personal reminder for {self.owner}: {self.title} is due on {self.due_date}."


class WorkTask(TaskBase):
    """Represents a work-related task."""

    def get_reminder_message(self):
        return f"Work reminder for {self.owner}: {self.title} deadline is {self.due_date}."


class User:
    """Represents a user who owns tasks."""
    
    def __init__(self, username: str):
        self.username = username
        self.tasks = []

    def add_task(self, task: TaskBase):
        self.tasks.append(task)

    def remove_task(self, task_title: str):
        for task in self.tasks:
            if task.title.lower() == task_title.lower():
                self.tasks.remove(task)
                return True
        return False

    def get_due_today_tasks(self):
        today = date.today().isoformat()
        return [
            task for task in self.tasks
            if task.due_date == today and not task.completed
        ]

    def to_dict(self):
        return {
            "username": self.username,
            "tasks": [task.to_dict() for task in self.tasks],
        }
    