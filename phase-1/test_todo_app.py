#!/usr/bin/env python3
"""
Test script for the Todo Console Application
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.todo.services import TodoListService as TodoList
from src.todo.models import TaskStatus, Task


def test_basic_functionality():
    """Test the basic functionality of the todo app"""
    print("Testing basic functionality...")

    # Create a fresh todo list for testing
    todo_list = TodoList()

    # Test adding tasks
    print("1. Testing add functionality...")
    task_id1 = todo_list.add_task("Buy groceries")
    task_id2 = todo_list.add_task("Walk the dog")

    assert task_id1 == 1, f"Expected task_id 1, got {task_id1}"
    assert task_id2 == 2, f"Expected task_id 2, got {task_id2}"

    tasks = todo_list.get_all_tasks()
    assert len(tasks) == 2, f"Expected 2 tasks, got {len(tasks)}"

    print("   + Add functionality works")

    # Test viewing tasks
    print("2. Testing view functionality...")
    tasks = todo_list.get_all_tasks()
    descriptions = [task.description for task in tasks]
    assert "Buy groceries" in descriptions
    assert "Walk the dog" in descriptions
    print("   + View functionality works")

    # Test updating tasks
    print("3. Testing update functionality...")
    success = todo_list.update_task(task_id1, "Buy groceries and cook dinner")
    assert success, "Update should return True for valid task ID"

    updated_task = todo_list.get_task(task_id1)
    assert updated_task.description == "Buy groceries and cook dinner", f"Expected updated description, got {updated_task.description}"
    print("   + Update functionality works")

    # Test marking as complete
    print("4. Testing complete functionality...")
    success = todo_list.complete_task(task_id1, True)
    assert success, "Complete should return True for valid task ID"

    completed_task = todo_list.get_task(task_id1)
    assert completed_task.status == TaskStatus.COMPLETED, "Task should be marked as completed"
    print("   + Complete functionality works")

    # Test deleting tasks
    print("5. Testing delete functionality...")
    success = todo_list.delete_task(task_id2)
    assert success, "Delete should return True for valid task ID"

    remaining_tasks = todo_list.get_all_tasks()
    assert len(remaining_tasks) == 1, f"Expected 1 task after deletion, got {len(remaining_tasks)}"
    print("   + Delete functionality works")

    print("\nAll basic functionality tests passed! SUCCESS\n")


def test_edge_cases():
    """Test edge cases and error handling"""
    print("Testing edge cases...")

    todo_list = TodoList()

    # Test adding empty task
    print("1. Testing empty task handling...")
    try:
        todo_list.add_task("")
        assert False, "Should raise ValueError for empty task"
    except ValueError:
        print("   + Empty task correctly raises ValueError")

    # Test updating with empty description
    print("2. Testing empty update handling...")
    task_id = todo_list.add_task("Original task")
    try:
        todo_list.update_task(task_id, "")
        assert False, "Should raise ValueError for empty update"
    except ValueError:
        print("   + Empty update correctly raises ValueError")

    # Test operations on non-existent task
    print("3. Testing non-existent task handling...")
    success = todo_list.delete_task(999)
    assert not success, "Delete should return False for non-existent task"

    success = todo_list.update_task(999, "New description")
    assert not success, "Update should return False for non-existent task"

    success = todo_list.complete_task(999)
    assert not success, "Complete should return False for non-existent task"

    task = todo_list.get_task(999)
    assert task is None, "Get should return None for non-existent task"
    print("   + Non-existent task operations handled correctly")

    print("\nAll edge case tests passed! SUCCESS\n")


def main():
    """Run all tests"""
    print("Running tests for Todo Console Application...\n")

    test_basic_functionality()
    test_edge_cases()

    print("All tests passed! The Todo Console Application is working correctly.")


if __name__ == "__main__":
    main()