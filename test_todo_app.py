#!/usr/bin/env python3
"""
Test script for the Todo Console Application.
This script tests all functionality specified in specs/features/task-crud.md
"""

import sys
import os
# Add the current directory to the path so we can import todo_app
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from todo_app import TodoManager, Task


def test_task_crud_functionality():
    """Test all CRUD functionality as specified in the requirements."""
    print("Testing Task CRUD functionality...")
    
    # Initialize the manager
    manager = TodoManager()
    
    # Test 1: Add Task (from spec - "The task is added to the in-memory list with a unique ID and 'incomplete' status")
    print("\n1. Testing Add Task functionality...")
    task1 = manager.add_task("Buy groceries")
    assert task1.id == 1, f"Expected ID 1, got {task1.id}"
    assert task1.description == "Buy groceries", f"Expected 'Buy groceries', got '{task1.description}'"
    assert task1.completed == False, f"Expected completed=False, got {task1.completed}"
    print("   ✓ Task added with unique ID and incomplete status")
    
    task2 = manager.add_task("Walk the dog")
    assert task2.id == 2, f"Expected ID 2, got {task2.id}"
    print("   ✓ Second task added with auto-incremented ID")
    
    # Test 2: View/Read Tasks (from spec - "All tasks are displayed with their ID, description, and completion status")
    print("\n2. Testing View Tasks functionality...")
    tasks = manager.list_tasks()
    assert len(tasks) == 2, f"Expected 2 tasks, got {len(tasks)}"
    assert tasks[0].id == 1 and tasks[0].description == "Buy groceries"
    assert tasks[1].id == 2 and tasks[1].description == "Walk the dog"
    print("   ✓ All tasks can be retrieved and viewed")
    
    # Test 3: Complete Task (from spec - "The task status is changed to 'complete'")
    print("\n3. Testing Complete Task functionality...")
    success = manager.complete_task(1)
    assert success == True, "Expected complete_task to return True"
    completed_task = manager.get_task(1)
    assert completed_task is not None, "Task should still exist after completion"
    assert completed_task.completed == True, f"Expected completed=True, got {completed_task.completed}"
    print("   ✓ Task status changed to complete")
    
    # Test 4: Update Task (from spec - "The task description is updated in the system")
    print("\n4. Testing Update Task functionality...")
    success = manager.update_task(2, "Walk the golden retriever")
    assert success == True, "Expected update_task to return True"
    updated_task = manager.get_task(2)
    assert updated_task.description == "Walk the golden retriever", f"Expected updated description, got '{updated_task.description}'"
    print("   ✓ Task description updated successfully")
    
    # Test 5: Delete Task (from spec - "The task is removed from the system")
    print("\n5. Testing Delete Task functionality...")
    initial_count = len(manager.list_tasks())
    success = manager.delete_task(1)
    assert success == True, "Expected delete_task to return True"
    remaining_tasks = manager.list_tasks()
    assert len(remaining_tasks) == initial_count - 1, f"Expected {initial_count - 1} tasks after deletion, got {len(remaining_tasks)}"
    assert manager.get_task(1) is None, "Deleted task should not be retrievable"
    print("   ✓ Task successfully removed from the system")
    
    # Test 6: Error handling for invalid operations
    print("\n6. Testing Error Handling...")
    
    # Try to update a non-existent task
    success = manager.update_task(999, "Non-existent task")
    assert success == False, "Expected update_task to return False for non-existent task"
    print("   ✓ Properly handles update for non-existent task")
    
    # Try to complete a non-existent task
    success = manager.complete_task(999)
    assert success == False, "Expected complete_task to return False for non-existent task"
    print("   ✓ Properly handles completion of non-existent task")
    
    # Try to delete a non-existent task
    success = manager.delete_task(999)
    assert success == False, "Expected delete_task to return False for non-existent task"
    print("   ✓ Properly handles deletion of non-existent task")
    
    # Try to add a task with empty description
    try:
        manager.add_task("")
        assert False, "Expected ValueError for empty description"
    except ValueError:
        print("   ✓ Properly validates empty task description")
    
    # Try to update with empty description
    try:
        manager.update_task(2, "")
        assert False, "Expected ValueError for empty description"
    except ValueError:
        print("   ✓ Properly validates empty update description")
    
    print("\n🎉 All tests passed! The application implements all functionality specified in the CRUD spec.")
    
    # Final state verification
    final_tasks = manager.list_tasks()
    print(f"\nFinal state: {len(final_tasks)} task(s) remaining:")
    for task in final_tasks:
        print(f"  {task}")


def test_task_string_representation():
    """Test the string representation of tasks."""
    print("\n7. Testing Task String Representation...")
    
    # Test incomplete task
    incomplete_task = Task(1, "Test task")
    task_str = str(incomplete_task)
    assert "[○] 1: Test task" in task_str, f"Expected incomplete marker, got '{task_str}'"
    print("   ✓ Incomplete task string representation correct")
    
    # Test complete task
    complete_task = Task(2, "Completed task", completed=True)
    task_str = str(complete_task)
    assert "[✓] 2: Completed task" in task_str, f"Expected complete marker, got '{task_str}'"
    print("   ✓ Complete task string representation correct")


if __name__ == "__main__":
    print("Running Todo App functionality tests...")
    print("="*60)
    
    test_task_crud_functionality()
    test_task_string_representation()
    
    print("="*60)
    print("✅ All tests completed successfully!")
    print("The Python Console Todo App fully implements the spec in specs/features/task-crud.md")