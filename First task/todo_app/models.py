"""
Module: models.py
Defines the Task class representing individual tasks in the system.
Includes fields validation for priorities and due dates.
"""

import datetime


class Task:
    """
    Represents a single to-do task with core attributes and actions.
    """
    PRIORITIES = {"High", "Medium", "Low"}
    STATUSES = {"Pending", "Completed"}

    def __init__(self, task_id, title, description, priority, due_date, created_date=None, completed_date=None, status="Pending"):
        """
        Initialize a new Task instance.
        
        :param task_id: Unique integer identifier.
        :param title: The title of the task (must be non-empty).
        :param description: Brief details of the task.
        :param priority: 'High', 'Medium', or 'Low'.
        :param due_date: Due date string in format 'YYYY-MM-DD' or None/empty string.
        :param created_date: Creation date string. Defaults to today's date in YYYY-MM-DD format.
        :param completed_date: Completion date string if status is Completed, else None.
        :param status: 'Pending' or 'Completed'.
        """
        self.task_id = int(task_id)
        
        # Verify title is not empty
        title_str = str(title).strip()
        if not title_str:
            raise ValueError("Task title cannot be empty.")
        self.title = title_str
        
        self.description = str(description).strip()
        
        # Setter methods handle verification
        self.set_priority(priority)
        self.set_due_date(due_date)
        
        self.created_date = created_date or datetime.date.today().isoformat()
        self.completed_date = completed_date
        
        status_str = str(status).strip().capitalize()
        self.status = status_str if status_str in self.STATUSES else "Pending"

    def set_priority(self, priority):
        """
        Validates and sets task priority.
        """
        p = str(priority).strip().capitalize()
        if p not in self.PRIORITIES:
            raise ValueError(f"Invalid priority '{priority}'. Must be one of {sorted(list(self.PRIORITIES))}.")
        self.priority = p

    def set_due_date(self, due_date):
        """
        Validates and sets the task's due date. Expects 'YYYY-MM-DD' format or empty values.
        """
        if not due_date or str(due_date).strip() == "":
            self.due_date = None
            return
            
        due_date_str = str(due_date).strip()
        try:
            # Validate format YYYY-MM-DD
            datetime.datetime.strptime(due_date_str, "%Y-%m-%d")
            self.due_date = due_date_str
        except ValueError:
            raise ValueError(f"Invalid date format '{due_date}'. Expected 'YYYY-MM-DD'.")

    def mark_completed(self, completed_date=None):
        """
        Marks the task as completed and sets the completed timestamp.
        """
        self.status = "Completed"
        self.completed_date = completed_date or datetime.date.today().isoformat()

    def update_task(self, title=None, description=None, priority=None, due_date=None):
        """
        Updates task attributes if new valid values are provided.
        """
        if title is not None:
            title_str = str(title).strip()
            if not title_str:
                raise ValueError("Task title cannot be empty.")
            self.title = title_str
            
        if description is not None:
            self.description = str(description).strip()
            
        if priority is not None:
            self.set_priority(priority)
            
        if due_date is not None:
            self.set_due_date(due_date)

    def display_task(self):
        """
        Returns a formatted multi-line string detail of the task.
        """
        status_symbol = "✔" if self.status == "Completed" else "✘"
        due = self.due_date if self.due_date else "None"
        completed = f" | Completed: {self.completed_date}" if self.completed_date else ""
        return (
            f"[{status_symbol}] Task ID: {self.task_id} | Title: {self.title}\n"
            f"    Description: {self.description}\n"
            f"    Priority   : {self.priority} | Due Date: {due} | Created: {self.created_date}{completed}"
        )

    def to_dict(self):
        """
        Converts the Task object attributes into a dict for JSON storage.
        """
        return {
            "task_id": self.task_id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "due_date": self.due_date,
            "created_date": self.created_date,
            "completed_date": self.completed_date,
            "status": self.status
        }

    @classmethod
    def from_dict(cls, data):
        """
        Creates a Task instance from a serialized dict.
        """
        return cls(
            task_id=data["task_id"],
            title=data["title"],
            description=data["description"],
            priority=data["priority"],
            due_date=data["due_date"],
            created_date=data.get("created_date"),
            completed_date=data.get("completed_date"),
            status=data.get("status", "Pending")
        )
