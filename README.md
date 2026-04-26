# TO-DO-LIST System

## Introduction

### What is this application?

This application is a TO-DO-LIST system that allows users to manage their tasks.
Users can create, remove, and view tasks, as well as receive reminders for tasks due on the current day.

The system is inspired by the "Birthday Reminder" concept but adapted for task management.

This project was developed as part of an Object-Oriented Programming coursework.

---

### How to run the program?

1. Open the project in Visual Studio Code
2. Open terminal
3. Run:

```bash
python main.py
```

---

### How to run tests?

Open terminal and run the following command:

```bash
python -m unittest discover Tests
```

---

### How to use the program?

After running, you will see a menu:

* Add user
* Add task
* Remove task
* Print all tasks
* Print today's reminders
* Send today's notifications

Follow on-screen instructions to interact with the system.

---

## Body / Analysis

### Functional Requirements Implementation

The system implements the following functionality:

* Add/remove tasks
* Print task list
* Save tasks to file (JSON)
* Load tasks from file
* Send reminders for tasks due today
* Support multiple users

---

### Object-Oriented Programming (OOP) Principles

#### Encapsulation

Encapsulation is used by making class attributes private using `_`.

Example:

```python
self._title
self._completed
```

Access is provided through getter methods (`@property`).

---

#### Inheritance

Inheritance is used with a base class `TaskBase`.

```python
class PersonalTask(TaskBase):
    pass

class WorkTask(TaskBase):
    pass
```

Both classes inherit common behavior from the base class.

---

#### Abstraction

Abstraction is implemented using an abstract class `TaskBase`.

```python
from abc import ABC, abstractmethod

class TaskBase(ABC):

    @abstractmethod
    def get_reminder_message(self):
        pass
```

This forces subclasses to implement their own reminder logic.

---

#### Polymorphism

Polymorphism is achieved through method overriding.

```python
def get_reminder_message(self):
    return "Different message depending on task type"
```

Each task type returns a different message.

---

### Design Patterns Used

#### Factory Pattern

The `TaskFactory` class is used to create task objects.

```python
TaskFactory.create_task(task_type, title, due_date, owner)
```

This allows flexible creation of different task types without modifying main logic.

---

#### Singleton Pattern

The `StorageManager` uses Singleton pattern:

```python
_instance = None
```

This ensures only one instance is responsible for file operations.

---

### Composition / Aggregation

The `User` class contains a list of tasks:

```python
self.tasks = []
```

This is an example of composition, where a user "has" tasks.

---

### File Reading and Writing

The system saves and loads data using JSON files.

* `save_users()` writes data to file
* `load_users()` reads data from file

---

### Testing

Unit tests are implemented using Python `unittest`.

Tests cover:

* Adding users
* Adding tasks
* Removing tasks
* Storage functionality

---

## Results

* The system successfully supports multiple users and tasks
* Tasks are saved and loaded correctly from a file
* Notifications for tasks due today work as expected
* OOP principles were successfully applied
* Unit tests validate core functionality

---

## Conclusions

This project demonstrates the use of object-oriented programming in a real application.

The TO-DO-LIST system allows efficient task management and reminder functionality.

### Future Improvements

* Add graphical user interface (GUI)
* Add task priority levels
* Add time-based deadlines
* Implement email notifications

---

## References

* https://www.markdownguide.org/basic-syntax/
* https://docs.python.org/
