#!/usr/bin/env python3
"""
Phase I: In-Memory Python Console Todo Application

This application implements a basic todo list in memory with the following functionality:
- Add tasks
- View tasks
- Delete tasks
- Update tasks
- Mark tasks as complete/incomplete

Based on the feature specification: specs/features/phase1-basic-todo.md
"""

import sys
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from enum import Enum


class TaskStatus(Enum):
    PENDING = "pending"
    COMPLETED = "completed"


@dataclass
class Task:
    """Represents a single todo task"""
    id: int
    description: str
    status: TaskStatus = TaskStatus.PENDING


class TodoList:
    """Manages the collection of tasks in memory"""

    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id: int = 1

    def add_task(self, description: str) -> int:
        """Add a new task and return its ID"""
        if not description.strip():
            raise ValueError("Task description cannot be empty")

        task_id = self.next_id
        task = Task(id=task_id, description=description.strip())
        self.tasks[task_id] = task
        self.next_id += 1
        return task_id

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID"""
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> List[Task]:
        """Get all tasks"""
        return list(self.tasks.values())

    def update_task(self, task_id: int, description: str) -> bool:
        """Update a task's description"""
        if task_id not in self.tasks:
            return False

        if not description.strip():
            raise ValueError("Task description cannot be empty")

        self.tasks[task_id].description = description.strip()
        return True

    def delete_task(self, task_id: int) -> bool:
        """Delete a task by ID"""
        if task_id not in self.tasks:
            return False

        del self.tasks[task_id]
        return True

    def complete_task(self, task_id: int, completed: bool = True) -> bool:
        """Mark a task as complete or incomplete"""
        if task_id not in self.tasks:
            return False

        self.tasks[task_id].status = TaskStatus.COMPLETED if completed else TaskStatus.PENDING
        return True

    def get_next_id(self) -> int:
        """Get the next available task ID"""
        return self.next_id


class TodoApp:
    """Main console application for the todo list"""

    def __init__(self):
        self.todo_list = TodoList()

    def display_help(self):
        """Display help information"""
        print("\n=== Todo App Help ===")
        print("Commands:")
        print("  add <description>     - Add a new task")
        print("  view                  - View all tasks")
        print("  delete <id>           - Delete a task by ID")
        print("  update <id> <desc>    - Update a task description")
        print("  complete <id>         - Mark task as complete")
        print("  incomplete <id>       - Mark task as incomplete")
        print("  help                  - Show this help message")
        print("  quit                  - Exit the application")
        print("=====================\n")

    def display_tasks(self):
        """Display all tasks in a formatted way"""
        tasks = self.todo_list.get_all_tasks()

        if not tasks:
            print("\nNo tasks in your list. Add some tasks!\n")
            return

        print("\n=== Your Tasks ===")
        for task in tasks:
            status_symbol = "X" if task.status == TaskStatus.COMPLETED else "O"
            status_text = "COMPLETED" if task.status == TaskStatus.COMPLETED else "PENDING"
            print(f"[{task.id}] {status_symbol} {task.description} [{status_text}]")
        print("==================\n")

    def parse_command(self, user_input: str) -> tuple:
        """Parse user command and return (command, args)"""
        parts = user_input.strip().split()
        if not parts:
            return ("", [])

        command = parts[0].lower()
        args = parts[1:]
        return (command, args)

    def execute_command(self, command: str, args: List[str]) -> bool:
        """Execute a command and return True if should continue, False to quit"""
        try:
            if command == "add":
                if len(args) == 0:
                    print("Error: Please provide a task description. Usage: add <description>")
                    return True

                description = " ".join(args)
                task_id = self.todo_list.add_task(description)
                print(f"Added task with ID {task_id}: {description}")

            elif command == "view":
                self.display_tasks()

            elif command == "delete":
                if len(args) != 1:
                    print("Error: Please provide a task ID. Usage: delete <id>")
                    return True

                try:
                    task_id = int(args[0])
                    if self.todo_list.delete_task(task_id):
                        print(f"Deleted task with ID {task_id}")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Task ID must be a number")

            elif command == "update":
                if len(args) < 2:
                    print("Error: Please provide task ID and new description. Usage: update <id> <description>")
                    return True

                try:
                    task_id = int(args[0])
                    description = " ".join(args[1:])

                    if self.todo_list.update_task(task_id, description):
                        print(f"Updated task with ID {task_id} to: {description}")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Task ID must be a number")

            elif command == "complete":
                if len(args) != 1:
                    print("Error: Please provide a task ID. Usage: complete <id>")
                    return True

                try:
                    task_id = int(args[0])
                    if self.todo_list.complete_task(task_id, True):
                        print(f"Marked task with ID {task_id} as complete")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Task ID must be a number")

            elif command == "incomplete":
                if len(args) != 1:
                    print("Error: Please provide a task ID. Usage: incomplete <id>")
                    return True

                try:
                    task_id = int(args[0])
                    if self.todo_list.complete_task(task_id, False):
                        print(f"Marked task with ID {task_id} as incomplete")
                    else:
                        print(f"Error: Task with ID {task_id} not found")
                except ValueError:
                    print("Error: Task ID must be a number")

            elif command == "help":
                self.display_help()

            elif command in ["quit", "exit"]:
                print("Goodbye!")
                return False

            else:
                print(f"Unknown command: {command}. Type 'help' for available commands.")

        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")

        return True

    def run(self):
        """Run the main application loop"""
        print("Welcome to the Todo Console Application!")
        print("Type 'help' for available commands.")

        while True:
            try:
                user_input = input("\nEnter command: ").strip()

                if not user_input:
                    continue

                command, args = self.parse_command(user_input)

                if not self.execute_command(command, args):
                    break

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break


def main():
    """Main entry point"""
    app = TodoApp()
    app.run()


if __name__ == "__main__":
    main()