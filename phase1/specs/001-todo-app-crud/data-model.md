# Data Model: Todo In-Memory Python Console App

## Task Entity

### Properties
- **id**: `int` (required, unique, auto-incrementing)
- **title**: `str` (required, non-empty)
- **description**: `str` (optional, can be empty)
- **completed**: `bool` (required, default: False)

### Validation Rules
- `id` must be a positive integer
- `title` must be a non-empty string (1-200 characters)
- `description` can be any string up to 1000 characters
- `completed` must be a boolean value

### State Transitions
- `completed` can transition from `False` to `True` (incomplete → complete)
- `completed` can transition from `True` to `False` (complete → incomplete)

## TaskList Collection

### Properties
- **tasks**: `List[Task]` (required, initially empty)
- **next_id**: `int` (required, starts at 1, auto-incrementing)

### Operations
- `add_task(title: str, description: str = "")` → `Task`
- `get_task(task_id: int)` → `Optional[Task]`
- `update_task(task_id: int, title: str = None, description: str = None, completed: bool = None)` → `bool`
- `delete_task(task_id: int)` → `bool`
- `get_all_tasks()` → `List[Task]`
- `toggle_task_status(task_id: int)` → `bool`

### Validation Rules
- No duplicate IDs allowed
- Operations with invalid IDs return appropriate error indicators
- All operations maintain data integrity