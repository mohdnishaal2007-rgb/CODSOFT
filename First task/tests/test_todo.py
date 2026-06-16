"""
Module: test_todo.py
Unit testing suite for Task and TaskManager logic validation.
Run using: python -m unittest tests/test_todo.py
"""

import os
import unittest
import datetime
from todo_app.models import Task
from todo_app.manager import TaskManager


class TestTodoApp(unittest.TestCase):
    def setUp(self):
        """Pre-test environment setup."""
        self.test_file = "test_tasks.json"
        # Ensure file cleanup
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        self.manager = TaskManager(self.test_file)

    def tearDown(self):
        """Post-test environment cleanup."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists(self.test_file + ".corrupt"):
            os.remove(self.test_file + ".corrupt")

    def test_task_creation(self):
        """Verifies correct task field initialization and sanitization."""
        task = Task(1, "  Test Title  ", "Desc", "high", "2026-06-16")
        self.assertEqual(task.task_id, 1)
        self.assertEqual(task.title, "Test Title")
        self.assertEqual(task.description, "Desc")
        self.assertEqual(task.priority, "High")
        self.assertEqual(task.due_date, "2026-06-16")
        self.assertEqual(task.status, "Pending")
        self.assertIsNone(task.completed_date)

    def test_task_invalid_priority(self):
        """Ensures that invalid priority values trigger value errors."""
        with self.assertRaises(ValueError):
            Task(1, "Title", "Desc", "Highest", "2026-06-16")

    def test_task_invalid_date(self):
        """Ensures that invalid date formats trigger value errors."""
        with self.assertRaises(ValueError):
            Task(1, "Title", "Desc", "High", "16-06-2026")
        with self.assertRaises(ValueError):
            Task(1, "Title", "Desc", "High", "2026-13-01")

    def test_task_empty_title(self):
        """Ensures that tasks cannot be initialized with blank titles."""
        with self.assertRaises(ValueError):
            Task(1, "   ", "Desc", "High", "2026-06-16")

    def test_task_mark_completed(self):
        """Verifies state transitioning and completion date logging."""
        task = Task(1, "Title", "Desc", "High", None)
        task.mark_completed()
        self.assertEqual(task.status, "Completed")
        self.assertEqual(task.completed_date, datetime.date.today().isoformat())

    def test_manager_add_task(self):
        """Verifies TaskManager's ability to append and auto-increment task IDs."""
        t1 = self.manager.add_task("T1", "D1", "Low", None)
        self.assertEqual(t1.task_id, 1)
        self.assertEqual(len(self.manager.tasks), 1)

        t2 = self.manager.add_task("T2", "D2", "Medium", "2026-07-20")
        self.assertEqual(t2.task_id, 2)
        self.assertEqual(len(self.manager.tasks), 2)

    def test_manager_update_task(self):
        """Verifies partial updates to task structures."""
        self.manager.add_task("T1", "D1", "Low", None)
        updated = self.manager.update_task(1, title="New Title", priority="High")
        self.assertEqual(updated.title, "New Title")
        self.assertEqual(updated.priority, "High")
        self.assertEqual(updated.description, "D1")

    def test_manager_delete_task(self):
        """Verifies task removal logic and persistence."""
        self.manager.add_task("T1", "D1", "Low", None)
        self.assertEqual(len(self.manager.tasks), 1)
        self.manager.delete_task(1)
        self.assertEqual(len(self.manager.tasks), 0)

    def test_manager_search(self):
        """Verifies text and category searching accuracy."""
        self.manager.add_task("Buy Groceries", "Milk and Eggs", "Medium", None)
        self.manager.add_task("Buy Books", "Python reference", "High", None)
        self.manager.add_task("Gym Workout", "Cardio routine", "Low", None)

        res = self.manager.search_task("buy", "title")
        self.assertEqual(len(res), 2)

        res_p = self.manager.search_task("high", "priority")
        self.assertEqual(len(res_p), 1)
        self.assertEqual(res_p[0].title, "Buy Books")

    def test_manager_filter(self):
        """Verifies pending, completed, and priority sorting filters."""
        self.manager.add_task("T1", "", "High", None)
        self.manager.add_task("T2", "", "Low", None)
        self.manager.mark_completed(2)

        pending = self.manager.filter_tasks("Pending")
        completed = self.manager.filter_tasks("Completed")
        high = self.manager.filter_tasks("High Priority")

        self.assertEqual(len(pending), 1)
        self.assertEqual(pending[0].title, "T1")
        self.assertEqual(len(completed), 1)
        self.assertEqual(completed[0].title, "T2")
        self.assertEqual(len(high), 1)

    def test_manager_statistics(self):
        """Verifies task metrics math calculations."""
        self.manager.add_task("T1", "", "High", None)
        self.manager.add_task("T2", "", "Low", None)
        self.manager.add_task("T3", "", "Medium", None)

        self.manager.mark_completed(1)
        self.manager.mark_completed(2)

        stats = self.manager.show_statistics()
        self.assertEqual(stats["total_tasks"], 3)
        self.assertEqual(stats["completed_tasks"], 2)
        self.assertEqual(stats["pending_tasks"], 1)
        self.assertEqual(stats["high_priority_count"], 1)
        self.assertEqual(stats["completion_percentage"], 66.67)


if __name__ == "__main__":
    unittest.main()
