"""
Todo In-Memory Python Console App
Utility module containing helper functions
"""
from typing import List, Callable
from task import Task


def display_tasks_table(tasks: List[Task]) -> None:
    """
    Display tasks in a formatted table
    
    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("No tasks found.")
        return
    
    # Calculate column widths
    id_width = max(2, len("ID"))
    title_width = max(5, len("Title"))
    desc_width = max(11, len("Description"))
    status_width = max(6, len("Status"))
    
    for task in tasks:
        id_width = max(id_width, len(str(task.id)))
        title_width = max(title_width, len(task.title))
        desc_width = max(desc_width, len(task.description))
        status_width = max(status_width, len("Complete" if task.completed else "Incomplete"))
    
    # Limit description width for readability
    desc_width = min(desc_width, 50)
    
    # Print header
    print(f"{'ID':<{id_width}} | {'Title':<{title_width}} | {'Description':<{desc_width}} | {'Status':<{status_width}}")
    print("-" * (id_width + title_width + desc_width + status_width + 8))
    
    # Print tasks
    for task in tasks:
        status = "Complete" if task.completed else "Incomplete"
        desc = task.description if len(task.description) <= desc_width else task.description[:desc_width-3] + "..."
        print(f"{task.id:<{id_width}} | {task.title:<{title_width}} | {desc:<{desc_width}} | {status:<{status_width}}")


def get_valid_input(prompt: str, validator: Callable[[str], bool], error_msg: str) -> str:
    """
    Get input from user with validation
    
    Args:
        prompt: Prompt message to display to the user
        validator: Function that takes a string and returns True if valid
        error_msg: Error message to display when validation fails
        
    Returns:
        str: Validated input from the user
    """
    while True:
        user_input = input(prompt).strip()
        if validator(user_input):
            return user_input
        else:
            print(error_msg)


def display_menu() -> None:
    """Display the main menu options"""
    print("\n" + "="*30)
    print("Todo App Menu:")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete")
    print("0. Exit")
    print("="*30)