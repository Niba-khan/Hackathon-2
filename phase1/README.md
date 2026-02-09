# Todo In-Memory Python Console App

A simple command-line todo application that stores tasks in memory with core CRUD operations (Add, View, Update, Delete, Mark Complete).

## Features

- Add new tasks with title and description
- View all tasks in a formatted table
- Update task details (title, description, status)
- Delete tasks by ID
- Mark tasks as complete/incomplete
- Menu-driven interface

## Requirements

- Python 3.13 or higher

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:
   ```bash
   cd <project-directory>
   ```

3. Ensure you have Python 3.13+ installed:
   ```bash
   python --version
   ```

## Usage

To run the todo application:

```bash
python src/main.py
```

## How to Use

Once the application starts, you'll see a menu with the following options:

```
Todo App Menu:
1. Add Task
2. View Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete
0. Exit
```

### Adding a Task
1. Select option `1`
2. Enter the task title when prompted
3. Optionally enter a task description
4. The task will be added with a unique ID and "Incomplete" status

### Viewing Tasks
1. Select option `2`
2. All tasks will be displayed in a table format with ID, Title, Description, and Status

### Updating a Task
1. Select option `3`
2. Enter the task ID when prompted
3. Choose what to update (title, description, or status)
4. Enter the new value

### Deleting a Task
1. Select option `4`
2. Enter the task ID when prompted
3. Confirm the deletion

### Marking a Task Complete
1. Select option `5`
2. Enter the task ID when prompted
3. The task status will toggle between "Complete" and "Incomplete"

### Exiting the Application
1. Select option `0`
2. The application will exit

## Example Workflow

Here's an example of a typical workflow:

1. Add a task: "Buy groceries"
2. Add another task: "Walk the dog"
3. View all tasks to confirm they were added
4. Mark "Walk the dog" as complete
5. Update the description of "Buy groceries"
6. View tasks again to see the changes
7. Exit the application

## Error Handling

The application handles various error conditions gracefully:

- Invalid task IDs will result in an error message
- Empty titles will be rejected when adding tasks
- Non-numeric input for task IDs will be rejected
- Attempting to operate on non-existent tasks will show an error message