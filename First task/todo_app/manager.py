"""
Module: manager.py
Defines the TaskManager class which controls task lists, searches, filters,
statistics and JSON file interaction.
"""

import os
import json
from .models import Task


class TaskManager:
    """
    Manages collection of tasks: addition, modification, removal, retrieval,
    searching, filtering, storage serialization, and metrics generation.
    """

    def __init__(self, file_path="tasks.json"):
        """
        Initializes the manager with a path to save tasks.
        Loads tasks from file immediately.
        """
        self.file_path = file_path
        self.tasks = []
        self.load_tasks()

    def load_tasks(self):
        """
        Reads tasks from the configured JSON file. If the file is missing,
        initializes an empty list and creates the file.
        In case of corrupted data, backs up the corrupted file and starts empty.
        """
        if not os.path.exists(self.file_path):
            self.tasks = []
            self.save_tasks()
            return

        try:
            with open(self.file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if not isinstance(data, list):
                    raise ValueError("Tasks format must be a list in JSON.")
                
                self.tasks = []
                for idx, item in enumerate(data):
                    try:
                        self.tasks.append(Task.from_dict(item))
                    except (KeyError, ValueError) as err:
                        print(f"[!] Warning: Skipping invalid task entry at position {idx}: {err}")
        except (json.JSONDecodeError, ValueError) as err:
            backup_path = self.file_path + ".corrupt"
            try:
                if os.path.exists(self.file_path):
                    os.rename(self.file_path, backup_path)
                    print(f"\n[!] ERROR: Tasks data file '{self.file_path}' was corrupted.")
                    print(f"    Existing file renamed to '{backup_path}' for inspection.")
                    print("    A new tasks list has been initialized.\n")
            except OSError:
                print(f"\n[!] ERROR: Corrupted file '{self.file_path}' could not be renamed. Starting fresh.\n")
            
            self.tasks = []
            self.save_tasks()

    def save_tasks(self):
        """
        Writes the current task list in JSON format to the storage file.
        """
        try:
            with open(self.file_path, "w", encoding="utf-8") as f:
                json.dump([task.to_dict() for task in self.tasks], f, indent=4)
        except IOError as e:
            raise IOError(f"Could not write to file '{self.file_path}': {e}")

    def _find_task(self, task_id):
        """
        Internal utility to retrieve a task by its task_id.
        Returns Task object or None if not found.
        """
        for task in self.tasks:
            if task.task_id == task_id:
                return task
        return None

    def add_task(self, title, description, priority, due_date):
        """
        Instantiates, appends and saves a new Task.
        Generates task_id sequentially.
        """
        next_id = max([task.task_id for task in self.tasks], default=0) + 1
        new_task = Task(
            task_id=next_id,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date
        )
        self.tasks.append(new_task)
        self.save_tasks()
        return new_task

    def view_tasks(self):
        """
        Returns all registered tasks.
        """
        return self.tasks

    def update_task(self, task_id, title=None, description=None, priority=None, due_date=None):
        """
        Updates attributes of the task with task_id. Saves updates.
        Raises ValueError if task is not found.
        """
        task = self._find_task(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} does not exist.")
        
        task.update_task(title=title, description=description, priority=priority, due_date=due_date)
        self.save_tasks()
        return task

    def delete_task(self, task_id):
        """
        Deletes the task matching task_id. Saves updates.
        Raises ValueError if task is not found.
        """
        task = self._find_task(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} does not exist.")
        
        self.tasks.remove(task)
        self.save_tasks()
        return task

    def mark_completed(self, task_id):
        """
        Sets completion flag on task matching task_id. Saves updates.
        Raises ValueError if task is not found.
        """
        task = self._find_task(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} does not exist.")
        
        task.mark_completed()
        self.save_tasks()
        return task

    def search_task(self, query, criteria):
        """
        Searches tasks.
        :param query: Text string search query.
        :param criteria: 'title', 'priority', or 'status'.
        Returns list of matching Tasks.
        """
        q = str(query).strip().lower()
        crit = str(criteria).strip().lower()
        
        if crit not in {"title", "priority", "status"}:
            raise ValueError(f"Invalid search criteria '{criteria}'. Must be title, priority or status.")
            
        results = []
        for task in self.tasks:
            if crit == "title":
                if q in task.title.lower():
                    results.append(task)
            elif crit == "priority":
                if q == task.priority.lower():
                    results.append(task)
            elif crit == "status":
                if q == task.status.lower():
                    results.append(task)
                    
        return results

    def filter_tasks(self, criteria):
        """
        Filters tasks.
        :param criteria: 'Pending', 'Completed', or 'High Priority'.
        Returns list of matching Tasks.
        """
        crit = str(criteria).strip().lower()
        
        if crit == "pending":
            return [t for t in self.tasks if t.status == "Pending"]
        elif crit == "completed":
            return [t for t in self.tasks if t.status == "Completed"]
        elif crit == "high priority":
            return [t for t in self.tasks if t.priority == "High"]
        else:
            raise ValueError(f"Invalid filter criteria '{criteria}'. Must be Pending, Completed, or High Priority.")

    def show_statistics(self):
        """
        Calculates and returns statistics of current tasks as a dictionary.
        """
        total = len(self.tasks)
        completed = len([t for t in self.tasks if t.status == "Completed"])
        pending = len([t for t in self.tasks if t.status == "Pending"])
        high_priority = len([t for t in self.tasks if t.priority == "High"])
        percentage = (completed / total * 100) if total > 0 else 0.0
        
        return {
            "total_tasks": total,
            "completed_tasks": completed,
            "pending_tasks": pending,
            "high_priority_count": high_priority,
            "completion_percentage": round(percentage, 2)
        }
