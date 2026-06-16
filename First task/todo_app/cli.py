"""
Module: cli.py
Contains the command-line interface logic, user prompts, input validation,
ANSI styling, and table formatting for the To-Do List Application.
"""

import os
import datetime
from .manager import TaskManager

# Try to enable Windows ANSI virtual terminal sequence parsing
if os.name == 'nt':
    # os.system('') enables ANSI escape sequences on Windows consoles
    os.system('')

# ANSI Colors Definitions for standard terminals
COLOR_HEADER = '\033[96m'   # Cyan
COLOR_BLUE = '\033[94m'     # Blue
COLOR_GREEN = '\033[92m'    # Green
COLOR_YELLOW = '\033[93m'   # Yellow
COLOR_RED = '\033[91m'      # Red
COLOR_PURPLE = '\033[95m'   # Purple
COLOR_BOLD = '\033[1m'      # Bold Text
COLOR_RESET = '\033[0m'     # Reset formatting


def print_header(title):
    """Prints a styled header line."""
    print(f"\n{COLOR_HEADER}{COLOR_BOLD}=== {title.upper()} ==={COLOR_RESET}")


def print_success(message):
    """Prints a green success message."""
    print(f"{COLOR_GREEN}✔ {message}{COLOR_RESET}")


def print_error(message):
    """Prints a red error message."""
    print(f"{COLOR_RED}✘ Error: {message}{COLOR_RESET}")


def print_info(message):
    """Prints a blue information message."""
    print(f"{COLOR_BLUE}ℹ {message}{COLOR_RESET}")


def get_non_empty_string(prompt_text):
    """Prompts the user until a non-empty string is provided."""
    while True:
        val = input(prompt_text).strip()
        if val:
            return val
        print_error("Input cannot be empty. Please enter a value.")


def get_priority_input(prompt_text, default="Medium"):
    """Prompts for and validates priority settings."""
    while True:
        val = input(prompt_text).strip().capitalize()
        if not val:
            return default
        if val in {"High", "Medium", "Low"}:
            return val
        print_error("Invalid priority. Choose from: High, Medium, Low.")


def get_date_input(prompt_text, allow_empty=True):
    """Prompts for and validates YYYY-MM-DD date inputs."""
    while True:
        val = input(prompt_text).strip()
        if not val and allow_empty:
            return None
        try:
            # Validate format YYYY-MM-DD
            datetime.datetime.strptime(val, "%Y-%m-%d")
            return val
        except ValueError:
            print_error("Invalid date format. Use YYYY-MM-DD (e.g., 2026-06-16).")


def get_int_input(prompt_text):
    """Prompts for and validates an integer input."""
    while True:
        val = input(prompt_text).strip()
        try:
            return int(val)
        except ValueError:
            print_error("Invalid ID. Please enter an integer number.")


def print_tasks_table(tasks):
    """Renders a tabular layout of task entries."""
    if not tasks:
        print_info("No tasks found matching the query/filter.")
        return

    header_fmt = f"{COLOR_BOLD}{'ID':<6} | {'Title':<25} | {'Priority':<10} | {'Due Date':<12} | {'Status':<10}{COLOR_RESET}"
    divider = "-" * 72
    print(header_fmt)
    print(divider)

    for t in tasks:
        # Status column coloring
        if t.status == "Completed":
            status_display = f"{COLOR_GREEN}Completed{COLOR_RESET}"
        else:
            status_display = f"{COLOR_YELLOW}Pending{COLOR_RESET}"

        # Priority column coloring
        if t.priority == "High":
            priority_display = f"{COLOR_RED}High{COLOR_RESET}"
        elif t.priority == "Medium":
            priority_display = f"{COLOR_YELLOW}Medium{COLOR_RESET}"
        else:
            priority_display = f"{COLOR_BLUE}Low{COLOR_RESET}"

        due = t.due_date if t.due_date else "None"

        # Truncate Title to fit table layout
        title = t.title
        if len(title) > 25:
            title = title[:22] + "..."

        print(f"{t.task_id:<6} | {title:<25} | {priority_display:<10} | {due:<12} | {status_display:<10}")
    print(divider)


def display_detailed_task(task):
    """
    Renders a detailed visual layout of a single task.
    """
    status_symbol = f"{COLOR_GREEN}✔ Completed{COLOR_RESET}" if task.status == "Completed" else f"{COLOR_YELLOW}✘ Pending{COLOR_RESET}"
    
    if task.priority == "High":
        priority_display = f"{COLOR_RED}High{COLOR_RESET}"
    elif task.priority == "Medium":
        priority_display = f"{COLOR_YELLOW}Medium{COLOR_RESET}"
    else:
        priority_display = f"{COLOR_BLUE}Low{COLOR_RESET}"

    due = task.due_date if task.due_date else "None"
    completed_info = f"\n  Completed Date: {task.completed_date}" if task.completed_date else ""

    card = (
        f"\n┌──────────────────────────────────────────────────┐\n"
        f"  Task #{task.task_id} Details\n"
        f"├──────────────────────────────────────────────────┤\n"
        f"  Title:        {task.title}\n"
        f"  Status:       {status_symbol}\n"
        f"  Priority:     {priority_display}\n"
        f"  Due Date:     {due}\n"
        f"  Created Date: {task.created_date}{completed_info}\n"
        f"  Description:  {task.description if task.description else '(No Description)'}\n"
        f"└──────────────────────────────────────────────────┘"
    )
    print(card)


def run_cli():
    """Main terminal interface execution loop."""
    # Data storage file targets task.json in workspace
    manager = TaskManager("tasks.json")

    while True:
        print_header("To-Do List Manager Dashboard")
        print("1. Add New Task")
        print("2. View All Tasks")
        print("3. View Task Details")
        print("4. Mark Task as Completed")
        print("5. Update Task Details")
        print("6. Delete Task")
        print("7. Search Tasks")
        print("8. Filter Tasks")
        print("9. Task Statistics Dashboard")
        print("10. Exit Application")

        choice = input("\nSelect option (1-10): ").strip()

        if choice == "1":
            print_header("Add New Task")
            title = get_non_empty_string("Enter title: ")
            description = input("Enter description (optional): ").strip()
            priority = get_priority_input("Enter priority (High/Medium/Low) [Medium]: ", default="Medium")
            due_date = get_date_input("Enter due date (YYYY-MM-DD, optional): ")

            try:
                task = manager.add_task(title, description, priority, due_date)
                print_success(f"Task #{task.task_id} '{task.title}' added successfully!")
            except Exception as e:
                print_error(f"Failed to add task: {e}")

        elif choice == "2":
            print_header("All Tasks")
            print_tasks_table(manager.view_tasks())

        elif choice == "3":
            print_header("View Task Details")
            task_id = get_int_input("Enter task ID: ")
            task = manager._find_task(task_id)
            if task:
                display_detailed_task(task)
            else:
                print_error(f"Task with ID {task_id} not found.")

        elif choice == "4":
            print_header("Mark Task as Completed")
            task_id = get_int_input("Enter task ID to mark as completed: ")
            try:
                task = manager.mark_completed(task_id)
                print_success(f"Task #{task.task_id} marked as completed!")
            except ValueError as e:
                print_error(e)
            except Exception as e:
                print_error(f"An unexpected error occurred: {e}")

        elif choice == "5":
            print_header("Update Task Details")
            task_id = get_int_input("Enter task ID to update: ")
            task = manager._find_task(task_id)
            if not task:
                print_error(f"Task with ID {task_id} not found.")
                continue

            print_info("Press Enter without typing to keep the current value.")
            
            title = input(f"New title [{task.title}]: ").strip() or None
            
            description = input(f"New description (or 'clear') [{task.description}]: ").strip()
            if description.lower() == 'clear':
                description_val = ""
            elif description == "":
                description_val = None
            else:
                description_val = description

            priority = input(f"New priority (High/Medium/Low) [{task.priority}]: ").strip().capitalize() or None
            if priority and priority not in {"High", "Medium", "Low"}:
                print_error("Invalid priority option. Skipping priority update.")
                priority = None

            due_date = input(f"New due date (YYYY-MM-DD or 'clear') [{task.due_date or 'None'}]: ").strip()
            if due_date.lower() == 'clear':
                due_date_val = ""
            elif due_date == "":
                due_date_val = None
            else:
                try:
                    datetime.datetime.strptime(due_date, "%Y-%m-%d")
                    due_date_val = due_date
                except ValueError:
                    print_error("Invalid date format. Skipping due date update.")
                    due_date_val = None

            try:
                updated = manager.update_task(
                    task_id,
                    title=title,
                    description=description_val,
                    priority=priority,
                    due_date=due_date_val
                )
                print_success(f"Task #{updated.task_id} updated successfully!")
            except ValueError as e:
                print_error(e)
            except Exception as e:
                print_error(f"An unexpected error occurred: {e}")

        elif choice == "6":
            print_header("Delete Task")
            task_id = get_int_input("Enter task ID to delete: ")
            confirm = input(f"Are you sure you want to permanently delete Task #{task_id}? (y/n): ").strip().lower()
            if confirm == 'y':
                try:
                    manager.delete_task(task_id)
                    print_success(f"Task #{task_id} deleted successfully.")
                except ValueError as e:
                    print_error(e)
                except Exception as e:
                    print_error(f"An unexpected error occurred: {e}")
            else:
                print_info("Deletion cancelled.")

        elif choice == "7":
            print_header("Search Tasks")
            print("Search by:")
            print("1. Title")
            print("2. Priority")
            print("3. Status")
            search_choice = input("Select search criteria (1-3): ").strip()

            criteria = None
            if search_choice == "1":
                criteria = "title"
            elif search_choice == "2":
                criteria = "priority"
            elif search_choice == "3":
                criteria = "status"
            else:
                print_error("Invalid criteria selection.")
                continue

            query = input(f"Enter search text for {criteria}: ").strip()
            results = manager.search_task(query, criteria)
            print_header(f"Search Results for '{query}' in {criteria.upper()}")
            print_tasks_table(results)

        elif choice == "8":
            print_header("Filter Tasks")
            print("Filter by:")
            print("1. Pending Tasks")
            print("2. Completed Tasks")
            print("3. High Priority Tasks")
            filter_choice = input("Select filter option (1-3): ").strip()

            criteria = None
            if filter_choice == "1":
                criteria = "Pending"
            elif filter_choice == "2":
                criteria = "Completed"
            elif filter_choice == "3":
                criteria = "High Priority"
            else:
                print_error("Invalid filter option.")
                continue

            results = manager.filter_tasks(criteria)
            print_header(f"{criteria.upper()} TASKS")
            print_tasks_table(results)

        elif choice == "9":
            print_header("Task Statistics Dashboard")
            stats = manager.show_statistics()
            print(f"Total Tasks:          {COLOR_BOLD}{stats['total_tasks']}{COLOR_RESET}")
            print(f"Completed Tasks:      {COLOR_GREEN}{stats['completed_tasks']}{COLOR_RESET}")
            print(f"Pending Tasks:        {COLOR_YELLOW}{stats['pending_tasks']}{COLOR_RESET}")
            print(f"High Priority Tasks:  {COLOR_RED}{stats['high_priority_count']}{COLOR_RESET}")
            print(f"Completion Rate:      {COLOR_BLUE}{stats['completion_percentage']}%{COLOR_RESET}")

            # Draw standard progress bar (30 blocks wide)
            bar_len = 30
            completed_bars = int(round((stats['completion_percentage'] / 100) * bar_len)) if stats['total_tasks'] > 0 else 0
            remaining_bars = bar_len - completed_bars
            progress_bar = f"{COLOR_GREEN}█{COLOR_RESET}" * completed_bars + "░" * remaining_bars
            print(f"Progress:             [{progress_bar}]")

        elif choice == "10":
            print_header("Application Terminated")
            print("Thank you for using the To-Do List Application! Goodbye.")
            break

        else:
            print_error("Invalid choice. Please enter a number between 1 and 10.")

        # Pause to let the user read output
        input("\nPress Enter to return to main menu...")
