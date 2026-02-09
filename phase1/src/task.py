"""
Todo In-Memory Python Console App
Task module containing the Task model and TaskList collection
"""
from typing import List, Optional


class Task:
    """Represents a single task in the todo list"""
    
    def __init__(self, id: int, title: str, description: str = "", completed: bool = False):
        """
        Initialize a Task instance
        
        Args:
            id: Unique identifier for the task
            title: Title of the task (required, non-empty)
            description: Description of the task (optional)
            completed: Status of the task (default: False)
        """
        if not isinstance(id, int) or id <= 0:
            raise ValueError("ID must be a positive integer")
        
        if not isinstance(title, str) or not title:
            raise ValueError("Title must be a non-empty string")
        
        if not isinstance(description, str):
            raise ValueError("Description must be a string")
        
        if not isinstance(completed, bool):
            raise ValueError("Completed must be a boolean value")
        
        self.id = id
        self.title = title
        self.description = description
        self.completed = completed
    
    def __repr__(self):
        """String representation of the task"""
        status = "Complete" if self.completed else "Incomplete"
        return f"Task(id={self.id}, title='{self.title}', description='{self.description}', completed={self.completed})"
    
    def to_dict(self):
        """Convert the task to a dictionary representation"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }


class TaskList:
    """Manages a collection of Task objects"""
    
    def __init__(self):
        """Initialize an empty task list with next_id starting at 1"""
        self.tasks: List[Task] = []
        self.next_id = 1
    
    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the task list
        
        Args:
            title: Title of the task (required, 1-200 characters)
            description: Description of the task (optional, 0-1000 characters)
            
        Returns:
            Task: The newly created Task object
        """
        # Validate inputs
        if not isinstance(title, str) or len(title) < 1 or len(title) > 200:
            raise ValueError("Title must be a string between 1 and 200 characters")
        
        if not isinstance(description, str) or len(description) > 1000:
            raise ValueError("Description must be a string with maximum 1000 characters")
        
        # Create and add the task
        task = Task(self.next_id, title, description, False)
        self.tasks.append(task)
        self.next_id += 1
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Get a task by its ID
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            Task: The task with the given ID, or None if not found
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks in the task list
        
        Returns:
            List[Task]: A list of all Task objects
        """
        return self.tasks.copy()
    
    def update_task(self, task_id: int, title: str = None, description: str = None, completed: bool = None) -> bool:
        """
        Update a task's properties
        
        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)
            completed: New completion status (optional)
            
        Returns:
            bool: True if the task was updated, False if not found
        """
        task = self.get_task(task_id)
        if not task:
            return False
        
        # Validate inputs if provided
        if title is not None:
            if not isinstance(title, str) or len(title) < 1 or len(title) > 200:
                raise ValueError("Title must be a string between 1 and 200 characters")
            task.title = title
        
        if description is not None:
            if not isinstance(description, str) or len(description) > 1000:
                raise ValueError("Description must be a string with maximum 1000 characters")
            task.description = description
        
        if completed is not None:
            if not isinstance(completed, bool):
                raise ValueError("Completed must be a boolean value")
            task.completed = completed
        
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            bool: True if the task was deleted, False if not found
        """
        task = self.get_task(task_id)
        if not task:
            return False
        
        self.tasks.remove(task)
        return True
    
    def toggle_task_status(self, task_id: int) -> bool:
        """
        Toggle the completion status of a task
        
        Args:
            task_id: The ID of the task to toggle
            
        Returns:
            bool: True if the task status was toggled, False if not found
        """
        task = self.get_task(task_id)
        if not task:
            return False
        
        task.completed = not task.completed
        return True