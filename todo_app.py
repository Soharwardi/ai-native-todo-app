#!/usr/bin/env python3
"""
AI-Native Todo Application - Phase I
Python Console Todo App

This application implements the task CRUD functionality as specified in
specs/features/task-crud.md with a command-based console interface.
"""

import json
from typing import Dict, List, Optional


class Task:
    """Represents a todo task with id, description, and completion status."""
    
    def __init__(self, task_id: int, description: str, completed: bool = False):
        self.id = task_id
        self.description = description
        self.completed = completed
    
    def to_dict(self) -> Dict:
        """Convert task to dictionary for serialization."""
        return {
            "id": self.id,
            "description": self.description,
            "completed": self.completed
        }
    
    def __str__(self) -> str:
        """String representation of the task."""
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}: {self.description}"


class TodoManager:
    """Manages the collection of tasks in memory."""
    
    def __init__(self):
        self.tasks: Dict[int, Task] = {}
        self.next_id = 1
    
    def add_task(self, description: str) -> Task:
        """Add a new task with a unique ID and 'incomplete' status."""
        if not description.strip():
            raise ValueError("Task description cannot be empty")
        
        task = Task(self.next_id, description.strip())
        self.tasks[self.next_id] = task
        self.next_id += 1
        return task
    
    def list_tasks(self) -> List[Task]:
        """Return all tasks in the system."""
        return list(self.tasks.values())
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID."""
        return self.tasks.get(task_id)
    
    def update_task(self, task_id: int, description: str) -> bool:
        """Update a task's description."""
        if task_id not in self.tasks:
            return False
        
        if not description.strip():
            raise ValueError("Task description cannot be empty")
        
        self.tasks[task_id].description = description.strip()
        return True
    
    def complete_task(self, task_id: int) -> bool:
        """Mark a task as complete."""
        if task_id not in self.tasks:
            return False
        
        self.tasks[task_id].completed = True
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """Remove a task from the system."""
        if task_id not in self.tasks:
            return False
        
        del self.tasks[task_id]
        return True


class TodoConsoleApp:
    """Main console application interface."""
    
    def __init__(self):
        self.manager = TodoManager()
        self.running = True
    
    def display_menu(self):
        """Display the command menu."""
        print("\n" + "="*50)
        print("AI-Native Todo Application - Phase I")
        print("="*50)
        print("Commands:")
        print("  add <description>     - Add a new task")
        print("  list                  - View all tasks")
        print("  update <id> <desc>    - Update task description")
        print("  complete <id>         - Mark task as complete")
        print("  delete <id>           - Delete a task")
        print("  help                  - Show this menu")
        print("  quit                  - Exit the application")
        print("="*50)
    
    def parse_command(self, user_input: str) -> List[str]:
        """Parse user input into command and arguments."""
        return user_input.strip().split()
    
    def handle_add(self, args: List[str]):
        """Handle the add command."""
        if len(args) < 2:
            print("Error: Please provide a task description. Usage: add <description>")
            return
        
        description = " ".join(args[1:])
        try:
            task = self.manager.add_task(description)
            print(f"Task added: {task}")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_list(self, args: List[str]):
        """Handle the list command."""
        tasks = self.manager.list_tasks()
        
        if not tasks:
            print("No tasks found.")
            return
        
        print("\nYour Tasks:")
        for task in tasks:
            print(f"  {task}")
    
    def handle_update(self, args: List[str]):
        """Handle the update command."""
        if len(args) < 3:
            print("Error: Please provide task ID and new description. Usage: update <id> <description>")
            return
        
        try:
            task_id = int(args[1])
        except ValueError:
            print("Error: Task ID must be a number")
            return
        
        description = " ".join(args[2:])
        
        try:
            success = self.manager.update_task(task_id, description)
            if success:
                print(f"Task {task_id} updated successfully")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError as e:
            print(f"Error: {e}")
    
    def handle_complete(self, args: List[str]):
        """Handle the complete command."""
        if len(args) < 2:
            print("Error: Please provide task ID. Usage: complete <id>")
            return
        
        try:
            task_id = int(args[1])
            success = self.manager.complete_task(task_id)
            if success:
                task = self.manager.get_task(task_id)
                print(f"Task {task_id} marked as complete: {task}")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError:
            print("Error: Task ID must be a number")
    
    def handle_delete(self, args: List[str]):
        """Handle the delete command."""
        if len(args) < 2:
            print("Error: Please provide task ID. Usage: delete <id>")
            return
        
        try:
            task_id = int(args[1])
            success = self.manager.delete_task(task_id)
            if success:
                print(f"Task {task_id} deleted successfully")
            else:
                print(f"Error: Task with ID {task_id} not found")
        except ValueError:
            print("Error: Task ID must be a number")
    
    def handle_help(self, args: List[str]):
        """Handle the help command."""
        self.display_menu()
    
    def handle_quit(self, args: List[str]):
        """Handle the quit command."""
        print("Thank you for using the AI-Native Todo Application!")
        self.running = False
    
    def handle_command(self, user_input: str):
        """Process user command."""
        if not user_input.strip():
            return
        
        parts = self.parse_command(user_input)
        command = parts[0].lower()
        
        command_handlers = {
            'add': self.handle_add,
            'list': self.handle_list,
            'update': self.handle_update,
            'complete': self.handle_complete,
            'delete': self.handle_delete,
            'help': self.handle_help,
            'quit': self.handle_quit,
            'exit': self.handle_quit,
        }
        
        if command in command_handlers:
            command_handlers[command](parts)
        else:
            print(f"Unknown command: {command}. Type 'help' for available commands.")
    
    def run(self):
        """Run the console application."""
        print("Welcome to the AI-Native Todo Application - Phase I")
        self.display_menu()
        
        while self.running:
            try:
                user_input = input("\nEnter command: ").strip()
                self.handle_command(user_input)
            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except EOFError:
                print("\n\nGoodbye!")
                break


def main():
    """Main entry point."""
    app = TodoConsoleApp()
    app.run()


if __name__ == "__main__":
    main()