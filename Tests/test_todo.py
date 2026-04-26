import os
import tempfile
import unittest

from factory import TaskFactory
from models import User
from storage import StorageManager
from todo_app import TodoApp


class TestTodoApp(unittest.TestCase):
    def setUp(self):
        StorageManager._instance = None
        self.temp_file = tempfile.NamedTemporaryFile(delete=False)
        self.temp_file.close()

        self.app = TodoApp()
        self.app.storage = StorageManager(self.temp_file.name)
        self.app.users = {}

    def tearDown(self):
        os.remove(self.temp_file.name)
        StorageManager._instance = None

    def test_add_user(self):
        result = self.app.add_user("Jonas")

        self.assertTrue(result)
        self.assertIn("Jonas", self.app.users)

    def test_add_duplicate_user(self):
        self.app.add_user("Jonas")
        result = self.app.add_user("Jonas")

        self.assertFalse(result)

    def test_add_task(self):
        self.app.add_task("Jonas", "personal", "Study Python", "2026-04-25")

        self.assertEqual(len(self.app.users["Jonas"].tasks), 1)
        self.assertEqual(self.app.users["Jonas"].tasks[0].title, "Study Python")

    def test_remove_task(self):
        self.app.add_task("Jonas", "personal", "Study Python", "2026-04-25")
        result = self.app.remove_task("Jonas", "Study Python")

        self.assertTrue(result)
        self.assertEqual(len(self.app.users["Jonas"].tasks), 0)

    def test_remove_missing_task(self):
        self.app.add_user("Jonas")
        result = self.app.remove_task("Jonas", "Missing task")

        self.assertFalse(result)

    def test_factory_creates_personal_task(self):
        task = TaskFactory.create_task(
            "personal",
            "Go shopping",
            "2026-04-25",
            "Jonas"
        )

        self.assertEqual(task.__class__.__name__, "PersonalTask")

    def test_factory_creates_work_task(self):
        task = TaskFactory.create_task(
            "work",
            "Finish report",
            "2026-04-25",
            "Jonas"
        )

        self.assertEqual(task.__class__.__name__, "WorkTask")

    def test_factory_invalid_task_type(self):
        with self.assertRaises(ValueError):
            TaskFactory.create_task(
                "school",
                "Math homework",
                "2026-04-25",
                "Jonas"
            )

    def test_storage_save_and_load_users(self):
        user = User("Jonas")
        task = TaskFactory.create_task(
            "personal",
            "Read book",
            "2026-04-25",
            "Jonas"
        )
        user.add_task(task)

        users = {"Jonas": user}
        self.app.storage.save_users(users)

        loaded_users = self.app.storage.load_users()

        self.assertIn("Jonas", loaded_users)
        self.assertEqual(len(loaded_users["Jonas"].tasks), 1)
        self.assertEqual(loaded_users["Jonas"].tasks[0].title, "Read book")


if __name__ == "__main__":
    unittest.main()