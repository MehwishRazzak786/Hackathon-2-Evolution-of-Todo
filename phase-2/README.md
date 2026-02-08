# The Evolution of Todo – Phase I

This project implements a basic in-memory Python console todo application as part of the "Evolution of Todo" project, following the Spec-Driven Development approach.

## Overview

This is Phase I of a 5-phase project that evolves a simple todo app into a cloud-native AI-powered system:

1. **Phase I**: In-Memory Python Console App (Current)
2. Phase II: Full-Stack Web Application
3. Phase III: AI-Powered Todo Chatbot
4. Phase IV: Local Kubernetes Deployment
5. Phase V: Advanced Cloud Deployment

## Features Implemented

- Add tasks with descriptions
- View all tasks with **enhanced table formatting** using Rich
- **Color-coded status indicators** (green for completed, red for pending)
- **Color-coded messages** (green for success, red for errors, yellow for warnings)
- Delete tasks by ID
- Update task descriptions
- Mark tasks as complete/incomplete
- Enhanced help with structured table display
- Command-line interface with improved UX
- Error handling for edge cases

## How to Run

```bash
python main.py
```

Or, if you have the project installed:

```bash
python -m src.todo.cli
```

## Commands

- `add <description>` - Add a new task
- `view` - View all tasks
- `delete <id>` - Delete a task by ID
- `update <id> <desc>` - Update a task description
- `complete <id>` - Mark task as complete
- `incomplete <id>` - Mark task as incomplete
- `help` - Show help message
- `quit` - Exit the application

## Project Structure

```
src/
├── todo/              # Todo application package
│   ├── __init__.py    # Package initialization
│   ├── models.py      # Data models (Task, TaskStatus)
│   ├── services.py    # Business logic (TodoListService)
│   └── cli.py         # Command-line interface
```

## Specification

This implementation follows the feature specifications in:
- `specs/features/phase1-basic-todo.md`
- `specs/features/phase1-comprehensive-spec.md`

As required by the project constitution and spec-driven development approach.

## Architecture

- **Domain Layer**: Task model and business rules (`models.py`)
- **Service Layer**: TodoList operations and data management (`services.py`)
- **Presentation Layer**: CLI parsing and user interaction (`cli.py`)
- **Entry Point**: Main application runner (`main.py`)

## Dependencies

- Python 3.13+
- Optional: rich (for enhanced CLI experience)
- Optional: colorama (for cross-platform colors)

Install dependencies with:
```bash
pip install -r requirements.txt
```