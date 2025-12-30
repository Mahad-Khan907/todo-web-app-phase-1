# CLI Todo Application

A command-line interface application for managing todo tasks with an interactive menu system.

## Features

- Add new tasks with title and optional description
- Update existing tasks
- List all tasks with completion status
- Toggle task completion status
- Delete tasks
- Interactive menu interface
- Tabulated display of tasks

## Requirements

- Python 3.13+
- Dependencies: `click`, `tabulate`, `pytest`, `ruff`

## Installation

1. Clone or download the repository
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   Or using the pyproject.toml:
   ```bash
   uv sync  # if using uv
   pip install click tabulate pytest ruff
   ```

## Usage

Run the application:
```bash
python src/main.py
```

The application will present an interactive menu with the following options:

1. **Add Task**: Prompt for title and description to create a new task
2. **Update Task**: Select a task by ID and update its title and description
3. **List Tasks**: Display all tasks in a tabulated format with completion status
4. **Toggle Task Complete**: Mark a task as complete/incomplete by ID
5. **Delete Task**: Remove a task by ID
6. **Exit**: Close the application

## Project Structure

```
src/
├── models.py      # Task dataclass definition
├── manager.py     # TodoManager business logic
└── main.py        # Interactive CLI interface
tests/
└── test_todo_app.py  # Unit tests
pyproject.toml     # Project dependencies and configuration
.python-version    # Python version specification
```

## Architecture

The application follows a 3-tier architecture:

1. **Models Layer** (`models.py`): Data representation with the `Task` dataclass
2. **Logic Layer** (`manager.py`): Business logic with the `TodoManager` class
3. **Presentation Layer** (`main.py`): Interactive CLI interface

## Testing

Run the tests:
```bash
python test_todo_app.py
```

Or with pytest:
```bash
pytest
```

## Code Quality

Lint the code:
```bash
ruff check src/
```

Format the code:
```bash
ruff format src/
```