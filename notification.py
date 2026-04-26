class NotificationService:
    """Service class for sending task notifications."""

    @staticmethod
    def send(task):
        print(f"NOTIFICATION: {task.get_reminder_message()}")