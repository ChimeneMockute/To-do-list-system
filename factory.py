from models import PersonalTask, WorkTask


class TaskFactory:
    """Factory class for creating task objects."""
    
    @staticmethod
    def create_task(task_type: str, title: str, due_date: str, owner: str):
        if task_type.lower() == "personal":
            return PersonalTask(title, due_date, owner)
        if task_type.lower() == "work":
            return WorkTask(title, due_date, owner)
        raise ValueError("Unknown task type. Choose 'personal' or 'work'.")
    