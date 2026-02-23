from datetime import datetime

# Validate title
def validate_task_title(title):
    # Check empty
    if not title or len(title.strip()) == 0:
        raise ValueError("Title cannot be empty.")
    return title.strip()

# Validate description
def validate_task_description(description):
    # Check empty
    if not description or len(description.strip()) == 0:
        raise ValueError("Description cannot be empty.")
    return description.strip()

# Validate due date
def validate_due_date(due_date):
    # Check format YYYY-MM-DD
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return due_date
    except ValueError:
        raise ValueError("Due date must be in YYYY-MM-DD format.")

