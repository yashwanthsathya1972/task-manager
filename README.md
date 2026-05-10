# 📝 Python Task Manager

A clean, well-structured CLI Task Manager that demonstrates key Python concepts.

## 🚀 Features

- ✅ Add, list, complete, and delete tasks
- 🏷️ Priority levels: Low, Medium, High
- 💾 Persistent storage using JSON
- 📊 Task statistics dashboard
- 🧪 Unit tests with pytest

## 🐍 Python Concepts Demonstrated

| Concept | Where Used |
|---|---|
| OOP (Classes & Inheritance) | `Task`, `TaskManager` classes |
| Enums | `Priority` enum |
| File I/O & JSON | `save()` / `load()` methods |
| List comprehensions | Filtering tasks |
| Type hints | All function signatures |
| `datetime` module | Task timestamps |
| `classmethod` | `Task.from_dict()` |
| Unit testing (pytest) | `tests/test_task_manager.py` |
| Exception handling | CLI input validation |

## 📁 Project Structure

```
python_mini_project/
├── main.py               # CLI entry point
├── requirements.txt      # Dependencies
├── README.md             # This file
├── src/
│   ├── __init__.py
│   └── task_manager.py   # Core logic
├── tests/
│   ├── __init__.py
│   └── test_task_manager.py  # Unit tests
└── data/
    └── tasks.json        # Auto-created on first run
```

## ▶️ Getting Started

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python main.py
```

### 3. Run the tests
```bash
python -m pytest tests/ -v
```

## 💡 Sample Session

```
==================================================
       📝  Python Task Manager  📝
==================================================

📋 MENU
------------------------------
  1. Add Task
  2. List All Tasks
  3. List Pending Tasks
  4. Complete a Task
  5. Delete a Task
  6. View Statistics
  7. Exit
------------------------------
Enter your choice: 1

➕ ADD NEW TASK
Title: Learn Python decorators
Description (optional): Study functools and wraps
Select Priority:
  1. Low
  2. Medium
  3. High
Enter choice (1-3) [default=2]: 3

✅ Task added: [1] ⬜ [High] Learn Python decorators
```

## 🧪 Test Output

```
tests/test_task_manager.py::TestTask::test_task_creation PASSED
tests/test_task_manager.py::TestTask::test_task_complete PASSED
tests/test_task_manager.py::TestTask::test_task_to_dict PASSED
tests/test_task_manager.py::TestTask::test_task_from_dict PASSED
tests/test_task_manager.py::TestTaskManager::test_add_task PASSED
tests/test_task_manager.py::TestTaskManager::test_complete_task PASSED
tests/test_task_manager.py::TestTaskManager::test_delete_task PASSED
tests/test_task_manager.py::TestTaskManager::test_persistence PASSED
...
```

---
Made with ❤️ using Python 3.10+
