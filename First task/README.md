# 📝 Production-Grade Python To-Do List Application

A fully functional, object-oriented, and persistent To-Do List command-line application built in Python. This project is developed to fulfill and exceed the requirements of **CodSoft Python Internship Task 1**.

---

## 📂 Project Directory Structure

The project follows a clean, professional, and modular Python package architecture:

```text
d:/anti/
├── todo_app/
│   ├── __init__.py      # Marks directory as a package and exposes modules
│   ├── models.py        # Contains Task model, data schemas & field validations
│   ├── manager.py       # TaskManager class handles CRUD, search, filter, and JSON I/O
│   └── cli.py           # Command-Line Interface, input validation, ANSI colors & dashboard
├── tests/
│   ├── __init__.py      # Marks tests directory as a package
│   └── test_todo.py     # Unittest suite validating 100% of core business logic
├── main.py              # Main entry point to run the application
└── README.md            # Comprehensive project documentation
```

---

## 🏗️ Project Architecture

The application is structured around a classic **model-controller-view (MCV) hybrid design** adapted for terminal applications:

1. **Model (`models.py`)**: Represents the data layer. The `Task` class encapsulates all attributes of a single task and enforces strict data validation (such as date formats and priority checks).
2. **Controller (`manager.py`)**: Handles the business logic and storage state. The `TaskManager` class acts as the database controller, managing list operations, calculations, searching, filtering, and JSON serialization.
3. **View/CLI (`cli.py`)**: Formulates the user interaction interface. It prompts for inputs, validates strings/ints/dates on the fly, colors outputs using ANSI escape sequences, and displays a graphical dashboard of statistics (including a text-based progress bar).
4. **Bootstrapper (`main.py`)**: Imports the CLI wrapper, handles standard terminations (such as CTRL+C), and launches the main menu.

---

## ⚙️ How JSON Storage Works

Persistence is implemented using Python's standard `json` module, making the application dependency-free and cross-platform:
* **Automatic Creation**: If `tasks.json` does not exist when the application boots, `TaskManager` initializes an empty file automatically containing `[]`.
* **On-the-Fly Loading**: When the app starts, it parses `tasks.json` and deserializes each dictionary back into an active `Task` object.
* **Auto-Save**: To guarantee zero data loss, the application invokes `save_tasks()` immediately following any write operation (Add, Update, Delete, or Mark Completed).
* **Corruption Recovery**: If the JSON file becomes corrupted or edited manually with syntax errors, `TaskManager` detects the format error, renames the corrupted file to `tasks.json.corrupt` (preserving the user's data for debug), notifies the user, and instantiates a clean database.

---

## 🧩 Class and Method Explanations

### `Task` Class (`todo_app/models.py`)
Encapsulates individual tasks and their state validations.

* **Attributes**:
  * `task_id` (`int`): Unique sequential identifier.
  * `title` (`str`): Short title. Enforces non-empty values.
  * `description` (`str`): Detailed notes.
  * `priority` (`str`): Must be "High", "Medium", or "Low".
  * `due_date` (`str`/`None`): Must match `YYYY-MM-DD` or remain empty.
  * `created_date` (`str`): Auto-set to the current date on creation.
  * `completed_date` (`str`/`None`): Logs completion date when finalized.
  * `status` (`str`): "Pending" or "Completed".
* **Methods**:
  * `set_priority(priority)`: Capitalizes and verifies that priority fits requirements.
  * `set_due_date(due_date)`: Verifies date matches the required format using `datetime.strptime`.
  * `mark_completed(completed_date=None)`: Marks status as completed and timestamps completion.
  * `update_task(title, description, priority, due_date)`: Applies partial updates to attributes if provided.
  * `display_task()`: Returns a multi-line formatted card representation.
  * `to_dict()`: Serializes Task attributes to a JSON-compatible dictionary.
  * `from_dict(data)`: Class method restoring a `Task` object from serialized dictionary data.

---

### `TaskManager` Class (`todo_app/manager.py`)
Acts as the controller managing the active task collection.

* **Methods**:
  * `load_tasks()`: Reads data from storage, catches parsing exceptions, and handles corruption.
  * `save_tasks()`: Serializes task array to a formatted JSON string.
  * `add_task(title, description, priority, due_date)`: Inserts a new Task, auto-generating the ID sequentially.
  * `view_tasks()`: Returns all active tasks.
  * `update_task(task_id, **kwargs)`: Updates specified task parameters and saves.
  * `delete_task(task_id)`: Removes task from the repository list and saves.
  * `mark_completed(task_id)`: Finalizes status of target task.
  * `search_task(query, criteria)`: Returns lists of tasks containing search terms in `title`, `priority`, or `status`.
  * `filter_tasks(criteria)`: Returns list filtered by `Pending`, `Completed`, or `High Priority`.
  * `show_statistics()`: Calculates execution metrics: totals, pending, completed count, high-priority count, and overall completion rate.

---

## 🚀 Execution Walkthrough and Sample Run

### Running the Application

1. **Verify Python Installation**: Make sure you have Python 3.8+ installed.
2. **Execute Terminal Tests**: Verify business logic first:
   ```bash
   python -m unittest tests/test_todo.py
   ```
3. **Start the App**:
   ```bash
   python main.py
   ```

---

### Sample Command-Line Prompts and Outputs

#### 1. Creating a Task (Option 1)
```text
=== ADD NEW TASK ===
Enter title: Buy groceries
Enter description (optional): Milk, Eggs, Bread, and Apples
Enter priority (High/Medium/Low) [Medium]: High
Enter due date (YYYY-MM-DD, optional): 2026-06-20

✔ Task #1 'Buy groceries' added successfully!
```

#### 2. Viewing Tasks in Tabular Layout (Option 2)
```text
=== ALL TASKS ===
ID     | Title                     | Priority   | Due Date     | Status    
------------------------------------------------------------------------
1      | Buy groceries             | High       | 2026-06-20   | Pending   
------------------------------------------------------------------------
```

#### 3. Task Statistics Dashboard (Option 9)
```text
=== TASK STATISTICS DASHBOARD ===
Total Tasks:          1
Completed Tasks:      0
Pending Tasks:        1
High Priority Tasks:  1
Completion Rate:      0.0%
Progress:             [░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░]
```

#### 4. Completing a Task (Option 4)
```text
=== MARK TASK AS COMPLETED ===
Enter task ID to mark as completed: 1

✔ Task #1 marked as completed!
```

#### 5. Viewing Statistics with Interactive Completion Progress
```text
=== TASK STATISTICS DASHBOARD ===
Total Tasks:          1
Completed Tasks:      1
Pending Tasks:        0
High Priority Tasks:  1
Completion Rate:      100.0%
Progress:             [██████████████████████████████]
```

---

## 🔮 Future Enhancements

* **Category Tagging**: Support labels/tags (e.g. Work, Personal, Shopping) to group tasks.
* **Reminder Alerts**: Set up background threads or system notifications to warn the user about overdue tasks.
* **Interactive UI**: Port the backend to a rich terminal environment using the `curses` or `textual` package.
* **Calendar Export**: Export tasks to standard `.ics` files for calendar integrations (like Google Calendar or Apple Calendar).
* **Sync Web Backend**: Enable REST API syncing to backup tasks on cloud databases.
