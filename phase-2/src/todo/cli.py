"""
Command-line interface for the Todo application
"""
import sys
from typing import List
from rich.console import Console
from rich.table import Table
from rich.text import Text
from .services import TodoListService
from .models import TaskStatus

console = Console()


class TodoCLI:
    """Command-line interface for the todo application"""

    def __init__(self):
        self.service = TodoListService()

    def display_help(self):
        """Display help information"""
        table = Table(title="Todo App Help", show_header=True, header_style="bold magenta")
        table.add_column("Command", style="cyan", no_wrap=True)
        table.add_column("Description", style="green")

        table.add_row("add <description>", "Add a new task")
        table.add_row("view", "View all tasks")
        table.add_row("delete <id>", "Delete a task by ID")
        table.add_row("update <id> <desc>", "Update a task description")
        table.add_row("complete <id>", "Mark task as complete")
        table.add_row("incomplete <id>", "Mark task as incomplete")
        table.add_row("help", "Show this help message")
        table.add_row("quit", "Exit the application")

        console.print("\n")
        console.print(table)
        console.print("\n")

    def display_tasks(self):
        """Display all tasks in a formatted way"""
        tasks = self.service.get_all_tasks()

        if not tasks:
            console.print("\n[bold yellow]No tasks in your list. Add some tasks![/bold yellow]\n")
            return

        table = Table(title="Your Tasks", show_header=True, header_style="bold blue")
        table.add_column("ID", style="dim", width=5)
        table.add_column("Status", style="bold", width=8)
        table.add_column("Description", style="cyan")
        table.add_column("Status Text", style="bold")

        for task in tasks:
            if task.completed:
                status_symbol = "[green]X[/green]"
                status_text = "[green]COMPLETED[/green]"
            else:
                status_symbol = "[red]O[/red]"
                status_text = "[red]PENDING[/red]"

            table.add_row(
                str(task.id),
                status_symbol,
                task.description,
                status_text
            )

        console.print("\n")
        console.print(table)
        console.print("\n")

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
                    console.print("[red]Error: Please provide a task description. Usage: add <description>[/red]")
                    return True

                description = " ".join(args)
                task_id = self.service.add_task(description)
                console.print(f"[green]Added task with ID {task_id}: {description}[/green]")

            elif command == "view":
                self.display_tasks()

            elif command == "delete":
                if len(args) != 1:
                    console.print("[red]Error: Please provide a task ID. Usage: delete <id>[/red]")
                    return True

                try:
                    task_id = int(args[0])
                    if self.service.delete_task(task_id):
                        console.print(f"[green]Deleted task with ID {task_id}[/green]")
                    else:
                        console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
                except ValueError:
                    console.print("[red]Error: Task ID must be a number[/red]")

            elif command == "update":
                if len(args) < 2:
                    console.print("[red]Error: Please provide task ID and new description. Usage: update <id> <description>[/red]")
                    return True

                try:
                    task_id = int(args[0])
                    description = " ".join(args[1:])

                    if self.service.update_task(task_id, description):
                        console.print(f"[green]Updated task with ID {task_id} to: {description}[/green]")
                    else:
                        console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
                except ValueError:
                    console.print("[red]Error: Task ID must be a number[/red]")

            elif command == "complete":
                if len(args) != 1:
                    console.print("[red]Error: Please provide a task ID. Usage: complete <id>[/red]")
                    return True

                try:
                    task_id = int(args[0])
                    if self.service.complete_task(task_id, True):
                        console.print(f"[green]Marked task with ID {task_id} as complete[/green]")
                    else:
                        console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
                except ValueError:
                    console.print("[red]Error: Task ID must be a number[/red]")

            elif command == "incomplete":
                if len(args) != 1:
                    console.print("[red]Error: Please provide a task ID. Usage: incomplete <id>[/red]")
                    return True

                try:
                    task_id = int(args[0])
                    if self.service.complete_task(task_id, False):
                        console.print(f"[green]Marked task with ID {task_id} as incomplete[/green]")
                    else:
                        console.print(f"[red]Error: Task with ID {task_id} not found[/red]")
                except ValueError:
                    console.print("[red]Error: Task ID must be a number[/red]")

            elif command == "help":
                self.display_help()

            elif command in ["quit", "exit"]:
                console.print("[green]Goodbye![/green]")
                return False

            else:
                console.print(f"[red]Unknown command: {command}. Type 'help' for available commands.[/red]")

        except ValueError as e:
            console.print(f"[red]Error: {e}[/red]")
        except Exception as e:
            console.print(f"[red]An unexpected error occurred: {e}[/red]")

        return True

    def run(self):
        """Run the main application loop"""
        console.print("[bold blue]Welcome to the Todo Console Application![/bold blue]")
        console.print("[bold]Type 'help' for available commands.[/bold]")

        while True:
            try:
                user_input = input("\nEnter command: ").strip()

                if not user_input:
                    continue

                command, args = self.parse_command(user_input)

                if not self.execute_command(command, args):
                    break

            except KeyboardInterrupt:
                console.print("\n\n[green]Goodbye![/green]")
                break
            except EOFError:
                console.print("\n\n[green]Goodbye![/green]")
                break


def main():
    """Main entry point"""
    app = TodoCLI()
    app.run()


if __name__ == "__main__":
    main()