# Task List: CLI Todo Application

**Feature**: CLI Todo Application
**Branch**: 002-cli-todo-app
**Date**: 2025-12-29
**Spec**: [specs/002-cli-todo-app/spec.md](../specs/002-cli-todo-app/spec.md)
**Plan**: [specs/002-cli-todo-app/plan.md](../specs/002-cli-todo-app/plan.md)

## Overview

This document defines the implementation tasks for the CLI Todo Application, organized by development phases. Each task includes acceptance criteria and dependencies.

## Phase 1: Setup (Shared Infrastructure)

### Task 1.1: Initialize Project with UV
**Objective**: Set up the project structure using UV package manager
**Dependencies**: None
**Acceptance Criteria**:
- [ ] Create pyproject.toml with project metadata
- [ ] Set Python version requirement to 3.13+
- [ ] Initialize src/ directory structure
- [ ] Create tests/ directory structure

**Implementation Steps**:
1. Run `uv init` in project root
2. Configure pyproject.toml with required dependencies
3. Create directory structure

### Task 1.2: Configure Python Version
**Objective**: Set up Python version specification
**Dependencies**: Task 1.1
**Acceptance Criteria**:
- [ ] Create .python-version file with "3.13" content
- [ ] Verify version compatibility

**Implementation Steps**:
1. Create .python-version file
2. Add "3.13" as content

### Task 1.3: Install Dependencies
**Objective**: Install all required dependencies
**Dependencies**: Task 1.1
**Acceptance Criteria**:
- [ ] Click library installed and importable
- [ ] Tabulate library installed and importable
- [ ] Ruff linter installed and executable
- [ ] Pytest installed and executable

**Implementation Steps**:
1. Install click: `uv add click`
2. Install tabulate: `uv add tabulate`
3. Install ruff: `uv add --dev ruff`
4. Install pytest: `uv add --dev pytest`

## Phase 2: Foundational (Blocking Prerequisites)

### Task 2.1: Create Task Dataclass
**Objective**: Implement the Task dataclass in models.py
**Dependencies**: Phase 1 complete
**Acceptance Criteria**:
- [ ] File src/models.py exists
- [ ] Task dataclass with id (int), title (str), description (Optional[str]), completed (bool)
- [ ] Proper imports for dataclasses and typing
- [ ] Default values set correctly (completed=False, description=None)

**Implementation Steps**:
1. Create src/models.py file
2. Import dataclasses and typing modules
3. Define Task dataclass with required attributes

### Task 2.2: Create TodoManager Skeleton
**Objective**: Implement basic TodoManager class structure
**Dependencies**: Task 2.1
**Acceptance Criteria**:
- [ ] File src/manager.py exists
- [ ] TodoManager class defined
- [ ] In-memory storage initialized (list for tasks)
- [ ] ID counter initialized
- [ ] Method signatures for all required operations defined (add_task, list_tasks, update_task, delete_task, toggle_task)

**Implementation Steps**:
1. Create src/manager.py file
2. Define TodoManager class
3. Initialize in-memory storage
4. Define method signatures with pass implementations

### Task 2.3: Create CLI Entry Point
**Objective**: Set up the basic CLI structure with Click
**Dependencies**: Task 2.1, Task 2.2
**Acceptance Criteria**:
- [ ] File src/main.py exists
- [ ] Click CLI application initialized
- [ ] Import statements for models and manager
- [ ] TodoManager instance created
- [ ] CLI app runs without errors (even if no commands yet)

**Implementation Steps**:
1. Create src/main.py file
2. Import click, models, and manager modules
3. Create TodoManager instance
4. Set up basic Click CLI structure

## Phase 3: User Story 1 - Add Task (P1)

### Task 3.1: Implement add_task Logic
**Objective**: Complete the add_task method in TodoManager
**Dependencies**: Task 2.2
**Acceptance Criteria**:
- [ ] add_task method generates unique IDs
- [ ] add_task validates title is not empty
- [ ] add_task creates Task instance and adds to storage
- [ ] add_task returns the ID of the created task
- [ ] Method handles edge cases (empty title)

**Implementation Steps**:
1. Implement ID generation logic
2. Add title validation
3. Create and store Task instance
4. Return task ID
5. Add error handling

### Task 3.2: Implement 'add' CLI Command
**Objective**: Create the 'add' command in main.py
**Dependencies**: Task 3.1, Task 2.3
**Acceptance Criteria**:
- [ ] 'add' command accepts title as required argument
- [ ] 'add' command accepts description as optional argument
- [ ] Command calls TodoManager.add_task
- [ ] Success message displayed with task ID
- [ ] Error handling for invalid input

**Implementation Steps**:
1. Create 'add' command with Click decorators
2. Define required title parameter
3. Define optional description parameter
4. Call TodoManager.add_task
5. Display success/error messages

## Phase 4: User Story 2 - View Tasks (P1)

### Task 4.1: Implement list_tasks Logic
**Objective**: Complete the list_tasks method in TodoManager
**Dependencies**: Task 2.2
**Acceptance Criteria**:
- [ ] list_tasks returns all tasks in storage
- [ ] Method works when no tasks exist
- [ ] Returns tasks in the order they were created
- [ ] No modification of stored tasks

**Implementation Steps**:
1. Implement list_tasks method
2. Return all tasks from storage
3. Handle empty list case

### Task 4.2: Implement 'list' CLI Command with Tabulate
**Objective**: Create the 'list' command with formatted output
**Dependencies**: Task 4.1, Task 2.3
**Acceptance Criteria**:
- [ ] 'list' command displays tasks in tabular format
- [ ] Table includes ID, Title, Description, and Status columns
- [ ] Status shown as [ ] for incomplete, [X] for complete
- [ ] Appropriate message when no tasks exist
- [ ] Uses tabulate library for formatting

**Implementation Steps**:
1. Create 'list' command with Click
2. Call TodoManager.list_tasks
3. Format data using tabulate
4. Display status with [ ]/[X] markers
5. Handle empty list case

## Phase 5: User Story 3 - Update Task (P2)

### Task 5.1: Implement update_task Logic
**Objective**: Complete the update_task method in TodoManager
**Dependencies**: Task 2.2
**Acceptance Criteria**:
- [ ] update_task locates task by ID
- [ ] update_task updates title and description
- [ ] update_task preserves other attributes (ID, completed status)
- [ ] Returns True on success, False if task doesn't exist
- [ ] Validates that title is not empty

**Implementation Steps**:
1. Implement task lookup by ID
2. Add update logic
3. Preserve unchanged attributes
4. Add validation and error handling
5. Return success/failure status

### Task 5.2: Implement 'update' CLI Command
**Objective**: Create the 'update' command in main.py
**Dependencies**: Task 5.1, Task 2.3
**Acceptance Criteria**:
- [ ] 'update' command accepts ID, title, and optional description
- [ ] Command calls TodoManager.update_task
- [ ] Success message displayed when update succeeds
- [ ] Error message when task ID doesn't exist
- [ ] Error handling for invalid input

**Implementation Steps**:
1. Create 'update' command with Click
2. Define ID, title (required), and description (optional) parameters
3. Call TodoManager.update_task
4. Display appropriate success/error messages

## Phase 6: User Story 4 - Mark Task Complete (P2)

### Task 6.1: Implement toggle_task Logic
**Objective**: Complete the toggle_task method in TodoManager
**Dependencies**: Task 2.2
**Acceptance Criteria**:
- [ ] toggle_task locates task by ID
- [ ] toggle_task flips the completed status (True ↔ False)
- [ ] Returns new completion status on success
- [ ] Returns None if task doesn't exist
- [ ] Preserves all other attributes

**Implementation Steps**:
1. Implement task lookup by ID
2. Add toggle logic for completed status
3. Return new status or None if not found
4. Preserve other attributes

### Task 6.2: Implement 'done' CLI Command
**Objective**: Create the 'done' command in main.py
**Dependencies**: Task 6.1, Task 2.3
**Acceptance Criteria**:
- [ ] 'done' command accepts ID as argument
- [ ] Command calls TodoManager.toggle_task
- [ ] Success message shows new status
- [ ] Error message when task ID doesn't exist
- [ ] Command toggles status each time it's run

**Implementation Steps**:
1. Create 'done' command with Click
2. Define ID parameter
3. Call TodoManager.toggle_task
4. Display new status or error message

## Phase 7: User Story 5 - Delete Task (P3)

### Task 7.1: Implement delete_task Logic
**Objective**: Complete the delete_task method in TodoManager
**Dependencies**: Task 2.2
**Acceptance Criteria**:
- [ ] delete_task locates task by ID
- [ ] delete_task removes task from storage
- [ ] Returns True on success, False if task doesn't exist
- [ ] Does not reuse deleted task's ID
- [ ] Preserves order of other tasks

**Implementation Steps**:
1. Implement task lookup by ID
2. Add deletion logic
3. Return success/failure status
4. Ensure ID is not reused

### Task 7.2: Implement 'delete' CLI Command
**Objective**: Create the 'delete' command in main.py
**Dependencies**: Task 7.1, Task 2.3
**Acceptance Criteria**:
- [ ] 'delete' command accepts ID as argument
- [ ] Command calls TodoManager.delete_task
- [ ] Success message displayed when deletion succeeds
- [ ] Error message when task ID doesn't exist
- [ ] Error handling for invalid input

**Implementation Steps**:
1. Create 'delete' command with Click
2. Define ID parameter
3. Call TodoManager.delete_task
4. Display appropriate success/error messages

## Phase 8: Polish & Cross-Cutting Concerns

### Task 8.1: Implement Ruff Linting
**Objective**: Set up and run ruff linter on all source code
**Dependencies**: All previous tasks
**Acceptance Criteria**:
- [ ] Ruff configuration file created (.ruff.toml)
- [ ] All source files pass ruff linting
- [ ] No linting errors or warnings remain
- [ ] Code follows configured style guidelines

**Implementation Steps**:
1. Create ruff configuration
2. Run ruff check on src/
3. Fix all linting issues
4. Verify clean linting results

### Task 8.2: Manual CLI Verification
**Objective**: Manually test all CLI commands and functionality
**Dependencies**: All previous tasks
**Acceptance Criteria**:
- [ ] Add command works with title and description
- [ ] Add command works with title only
- [ ] List command displays tasks correctly
- [ ] Update command modifies tasks properly
- [ ] Done command toggles completion status
- [ ] Delete command removes tasks properly
- [ ] All error cases handled appropriately

**Implementation Steps**:
1. Test add command with various inputs
2. Test list command with multiple tasks
3. Test update command functionality
4. Test done command toggling
5. Test delete command functionality
6. Test error conditions for each command

### Task 8.3: Write Unit Tests
**Objective**: Create comprehensive unit tests for all functionality
**Dependencies**: All implementation tasks
**Acceptance Criteria**:
- [ ] Test file for models (test_models.py) with Task dataclass tests
- [ ] Test file for manager (test_manager.py) with all method tests
- [ ] Test file for CLI (test_cli.py) with integration tests
- [ ] All tests pass
- [ ] Good coverage of edge cases and error conditions

**Implementation Steps**:
1. Create test_models.py with Task tests
2. Create test_manager.py with TodoManager method tests
3. Create test_cli.py with CLI integration tests
4. Run all tests and verify they pass

### Task 8.4: Create README and Documentation
**Objective**: Document the CLI Todo Application for users
**Dependencies**: All implementation tasks
**Acceptance Criteria**:
- [ ] README.md created with project overview
- [ ] Installation instructions included
- [ ] Usage examples for all commands
- [ ] Dependencies listed
- [ ] Contributing guidelines (optional)

**Implementation Steps**:
1. Create README.md file
2. Add project description
3. Include installation and usage instructions
4. Add examples for all commands
5. List dependencies and requirements