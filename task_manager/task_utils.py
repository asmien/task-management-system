from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date
)

# Define tasks list
tasks = []

# Add task
def add_task(title, description, due_date):
    # Validate inputs
    title = validate_task_title(title)
    description = validate_task_description(description)
    due_date = validate_due_date(due_date)

    # Create task dictionary
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }

    tasks.append(task)
    print("Task added successfully!")

# Mark task as complete
def mark_task_as_complete(index, tasks=tasks):
    # Check valid index
    if index < 0 or index >= len(tasks):
        print("Invalid task number.")
        return

    tasks[index]["completed"] = True
    print("Task marked as complete!")

# View pending tasks
def view_pending_tasks(tasks=tasks):
    # Show only incomplete tasks
    for i, task in enumerate(tasks):
        if not task["completed"]:
            print(f"{i}. {task['title']} - Due: {task['due_date']}")

# Calculate progress
def calculate_progress(tasks=tasks):
    if len(tasks) == 0:
        return 0

    completed = sum(1 for task in tasks if task["completed"])
    progress = (completed / len(tasks)) * 100
    return progress

