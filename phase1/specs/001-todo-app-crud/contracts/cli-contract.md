# CLI Interface Contract: Todo In-Memory Python Console App

## Overview
This document defines the interface contract for the Todo Console Application CLI. It specifies the expected inputs, outputs, and behaviors for each of the core operations.

## Command Structure
The application follows a menu-driven interface with numbered options:
- Input: Single digit representing menu choice (0-5)
- Output: Appropriate response based on selected operation

## Operations

### 1. Add Task
**Input**: 
- Menu selection: `1`
- Title: String (required, 1-200 characters)
- Description: String (optional, 0-1000 characters)

**Output**:
- Success: "Task added successfully with ID: {id}"
- Error: Appropriate error message

**Validation**:
- Title must not be empty
- Title must be 1-200 characters
- Description, if provided, must be ≤1000 characters

### 2. View Tasks
**Input**: 
- Menu selection: `2`

**Output**:
- Success: Table format showing ID, Title, Description, and Status
- Empty state: "No tasks found."

### 3. Update Task
**Input**:
- Menu selection: `3`
- Task ID: Integer (must exist in task list)
- Update field: Choice of title, description, or status
- New value: Appropriate value for the field being updated

**Output**:
- Success: "Task {id} updated successfully"
- Error: Appropriate error message

**Validation**:
- Task ID must exist
- New values must pass field-specific validation

### 4. Delete Task
**Input**:
- Menu selection: `4`
- Task ID: Integer (must exist in task list)

**Output**:
- Success: "Task {id} deleted successfully"
- Error: Appropriate error message

**Validation**:
- Task ID must exist

### 5. Mark Task Complete
**Input**:
- Menu selection: `5`
- Task ID: Integer (must exist in task list)

**Output**:
- Success: "Task {id} marked as {status}" where status is "complete" or "incomplete"
- Error: Appropriate error message

**Validation**:
- Task ID must exist

### 0. Exit
**Input**:
- Menu selection: `0`

**Output**:
- "Goodbye!" message and application termination

## Error Handling Contract
All operations must:
1. Validate inputs before processing
2. Provide clear, user-friendly error messages
3. Return to the main menu after any operation (success or failure)
4. Never crash the application

## Data Validation Contract
- Task titles: 1-200 characters, non-empty
- Task descriptions: 0-1000 characters
- Task IDs: Positive integers that exist in the current task list
- Task status: Boolean (True for complete, False for incomplete)