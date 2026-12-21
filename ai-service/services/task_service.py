# ============================================================
# PROJECT: SMART TASK MANAGER
# DAY 2 - PRACTICAL PROJECT IMPLEMENTATION
# FILE: services/task_service.py
# SECTIONS: 22 TO 30
# ============================================================


# ============================================================
# SECTION 22: IMPLEMENT TASK STORAGE AND VALIDATION
# ============================================================

# Store all task records in a Python list.
# Each task will be represented as a dictionary.
# This is temporary in-memory storage, not a database.

tasks = []

# Generate sequential IDs for newly created tasks.

next_task_id = 1

# Define the allowed task priorities using a tuple.
# A tuple is immutable, which is useful for fixed values.

ALLOWED_PRIORITIES = (
    "Low",
    "Medium",
    "High"
)


# Validate and normalize the priority entered by the user.

def validate_priority(priority: str) -> str:

    # Remove extra spaces and normalize capitalization.
    # Example: " high " becomes "High".

    priority = priority.strip().title()

    # Reject priorities that are not allowed.

    if priority not in ALLOWED_PRIORITIES:
        raise ValueError(
            "Priority must be Low, Medium or High"
        )

    return priority


# ============================================================
# SECTION 23: IMPLEMENT CREATE TASK
# CRUD OPERATION: CREATE
# ============================================================

# Create a new task, validate its information,
# assign a unique ID and store it in the tasks list.

def create_task(
    title: str,
    description: str,
    priority: str
) -> dict:

    # Access the global task ID counter.

    global next_task_id

    # Remove unnecessary spaces from the title.

    title = title.strip()

    # Reject empty task titles.

    if not title:
        raise ValueError(
            "Task title cannot be empty"
        )

    # Validate the supplied priority.

    priority = validate_priority(priority)

    # Create a dictionary representing the task.

    # task = {
    #     "id": next_task_id,
    #     "title": title,
    #     "description": description.strip(),
    #     "priority": priority,
    #     "status": "Pending"
    # }
    
    
    task = {
    "id": next_task_id,
    "title": title,
    "description": description.strip(),
    "priority": priority,
    "status": "Pending",
    "assigned_to": None
}

    # Add the new task to our task storage.

    tasks.append(task)

    # Increment the ID counter for the next task.
    # Using a counter avoids duplicate IDs after deletion.

    next_task_id += 1

    # Return a copy to protect the original dictionary.

    return task.copy()


# ============================================================
# SECTION 24: IMPLEMENT READ TASKS
# CRUD OPERATION: READ
# ============================================================

# Retrieve all available tasks.

def get_all_tasks() -> list:

    # Return copies of all task dictionaries.

    return [
        task.copy()
        for task in tasks
    ]


# Retrieve a specific task using its unique ID.

def get_task_by_id(task_id: int):

    # Iterate through all stored tasks.

    for task in tasks:

        # Check whether the current task ID matches.

        if task["id"] == task_id:
            return task.copy()

    # Return None when the task does not exist.

    return None


# ============================================================
# SECTION 25: IMPLEMENT UPDATE TASK
# CRUD OPERATION: UPDATE
# ============================================================

# Update an existing task's title, description and priority.
# The task ID and completion status remain unchanged.

def update_task(
    task_id: int,
    title: str,
    description: str,
    priority: str
):

    # Remove unnecessary spaces from the title.

    title = title.strip()

    # Validate the task title.

    if not title:
        raise ValueError(
            "Task title cannot be empty"
        )

    # Validate the new priority.

    priority = validate_priority(priority)

    # Search for the task using its ID.

    for task in tasks:

        if task["id"] == task_id:

            # Update the existing task fields.

            task["title"] = title
            task["description"] = description.strip()
            task["priority"] = priority

            # Return the updated task.

            return task.copy()

    # Return None if the task was not found.

    return None


# ============================================================
# SECTION 26: IMPLEMENT DELETE TASK
# CRUD OPERATION: DELETE
# ============================================================

# Delete an existing task using its unique ID.

def delete_task(task_id: int) -> bool:

    # enumerate() provides both the index and the task.

    for index, task in enumerate(tasks):

        # Find the matching task.

        if task["id"] == task_id:

            # Remove the task using its list index.

            tasks.pop(index)

            # Return True to indicate successful deletion.

            return True

    # Return False if the task does not exist.

    return False


# ============================================================
# SECTION 27: IMPLEMENT COMPLETE TASK
# ============================================================

# Change the status of an existing task to Completed.

def complete_task(task_id: int):

    # Search for the matching task.

    for task in tasks:

        if task["id"] == task_id:

            # Update the task status.

            task["status"] = "Completed"

            # Return the updated task.

            return task.copy()

    # Return None if the task does not exist.

    return None


# ============================================================
# SECTION 28: IMPLEMENT SEARCH TASKS
# ============================================================

# Search for tasks using a keyword in the task title.
# Searching is case-insensitive.

def search_tasks(keyword: str) -> list:

    # Remove spaces and convert the keyword to lowercase.

    keyword = keyword.strip().lower()

    # Reject empty search keywords.

    if not keyword:
        raise ValueError(
            "Search keyword cannot be empty"
        )

    # Return all tasks whose titles contain the keyword.
    # Convert titles to lowercase for case-insensitive search.

    return [
        task.copy()
        for task in tasks
        if keyword in task["title"].lower()
    ]


# ============================================================
# SECTION 29: IMPLEMENT FILTER TASKS
# ============================================================

# Filter tasks based on their priority.
# Later, this functionality will connect to a React dropdown.

def filter_by_priority(priority: str) -> list:

    # Validate and normalize the priority.

    priority = validate_priority(priority)

    # Return only tasks matching the selected priority.

    return [
        task.copy()
        for task in tasks
        if task["priority"] == priority
    ]


# ============================================================
# SECTION 30: IMPLEMENT TASK ANALYTICS
# ============================================================

# Calculate task management statistics.
# Later, these values will be displayed in the dashboard.

def get_task_statistics() -> dict:

    # Calculate the total number of tasks.

    total = len(tasks)

    # Count completed tasks.
    # sum() adds 1 for every completed task.

    completed = sum(
        1
        for task in tasks
        if task["status"] == "Completed"
    )

    # Calculate the number of pending tasks.

    pending = total - completed

    # Count high-priority tasks that are still pending.

    high_priority_pending = sum(
        1
        for task in tasks
        if task["priority"] == "High"
        and task["status"] == "Pending"
    )

    # Calculate the task completion percentage.
    # Avoid division by zero when there are no tasks.

    completion_rate = (
        completed / total * 100
        if total > 0
        else 0
    )

    # Return all calculated statistics as a dictionary.

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "high_priority_pending": high_priority_pending,
        "completion_rate": round(completion_rate, 2)
    }


# ============================================================
# END OF SECTIONS 22 TO 30
# ============================================================




# ==========================================================
# SECTION 38: ADDITIONAL BUSINESS LOGIC
# ==========================================================


# Assignment 1: Assign task to employee

def assign_task(task_id: int, employee: str):

    employee = employee.strip()

    if not employee:
        raise ValueError("Employee name cannot be empty")

    for task in tasks:

        if task["id"] == task_id:

            task["assigned_to"] = employee

            return task.copy()

    return None


# Assignment 2: Get completed tasks

def get_completed_tasks():

    return [
        task.copy()
        for task in tasks
        if task["status"] == "Completed"
    ]


# Assignment 3: Sort tasks by priority

def sort_tasks_by_priority():

    priority_order = {
        "High": 1,
        "Medium": 2,
        "Low": 3
    }

    sorted_tasks = sorted(
        tasks,
        key=lambda task: priority_order[task["priority"]]
    )

    return [task.copy() for task in sorted_tasks]


# Assignment 4: Calculate employee workload

def get_employee_workload():

    workload = {}

    for task in tasks:

        employee = task.get("assigned_to")

        if employee and task["status"] == "Pending":

            workload[employee] = workload.get(employee, 0) + 1

    return workload


# Assignment 5: Reopen completed task

def reopen_task(task_id: int):

    for task in tasks:

        if task["id"] == task_id:

            task["status"] = "Pending"

            return task.copy()

    return None


# ==========================================================
# END OF SECTION 38
# ==========================================================