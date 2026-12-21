# ============================================================
# PROJECT: SMART TASK MANAGER
# DAY 2: PYTHON FUNDAMENTALS
# FILE: learning/day02_fundamentals.py
# ============================================================

# PURPOSE:
# Learn Python fundamentals using real-world task management
# examples before implementing actual project business logic.
#
# NOTE:
# This file is for learning and practice only.
# It is independent of our FastAPI application.
# ============================================================


# ============================================================
# 1. PRINT STATEMENT
# ============================================================

# print() displays information in the terminal.
# It is useful for debugging and checking program output.

print("\n========== 1. PRINT STATEMENT ==========")

print("Welcome to Smart Task Manager")
print("Day 2 - Python Fundamentals")


# ============================================================
# 2. VARIABLES
# ============================================================

# A variable is a name used to store a value.
# Python does not require explicit variable type declarations.
#
# Real-world usage:
# Store task names, task IDs, priorities and employee details.

print("\n========== 2. VARIABLES ==========")

task_id = 101
task_name = "Develop REST API"
task_priority = "High"
task_status = "Pending"
is_completed = False

print("Task ID:", task_id)
print("Task Name:", task_name)
print("Task Priority:", task_priority)
print("Task Status:", task_status)
print("Is Completed:", is_completed)


# ============================================================
# 3. VARIABLE NAMING RULES
# ============================================================

# Python variable names:
# 1. Cannot start with a number.
# 2. Cannot contain spaces or hyphens.
# 3. Cannot use reserved keywords.
# 4. Are case-sensitive.
# 5. Can contain letters, numbers and underscores.
#
# Professional Python developers generally use snake_case.

print("\n========== 3. VARIABLE NAMING ==========")

# Valid variable names

task_name = "Develop API"
task_id = 101
employee_name = "Developer"
total_tasks = 10

print(task_name)
print(task_id)
print(employee_name)
print(total_tasks)

# Invalid variable names
# Keep these commented because they cause SyntaxError.

# 1task = "Develop API"
# task-name = "Develop API"
# class = "Develop API"
# task name = "Develop API"

# Python variables are case-sensitive.

task = "Backend Task"
Task = "Frontend Task"

print(task)
print(Task)

# Constants are generally written in uppercase.
# Python does not strictly prevent changing their values.

MAX_TASKS = 100
DEFAULT_PRIORITY = "Medium"

print(MAX_TASKS)
print(DEFAULT_PRIORITY)


# ============================================================
# 4. PYTHON DATA TYPES
# ============================================================

# Data types define the kind of value stored in a variable.
#
# str   - Text
# int   - Whole numbers
# float - Decimal numbers
# bool  - True or False
# None  - Absence of a value
# list  - Ordered, mutable collection
# tuple - Ordered, immutable collection
# set   - Collection of unique values
# dict  - Key-value pairs

print("\n========== 4. DATA TYPES ==========")

task_title = "Build Authentication API"   # String
task_id = 102                            # Integer
estimated_hours = 4.5                    # Float
is_completed = False                     # Boolean
assigned_to = None                       # NoneType

task_list = ["API", "Database", "UI"]     # List
priorities = ("Low", "Medium", "High")    # Tuple
skills = {"Python", "React", "Node.js"}   # Set

task_details = {
    "id": 102,
    "title": "Build Authentication API"
}                                       # Dictionary

# type() identifies the data type of a value.

print(task_title, type(task_title))
print(task_id, type(task_id))
print(estimated_hours, type(estimated_hours))
print(is_completed, type(is_completed))
print(assigned_to, type(assigned_to))
print(task_list, type(task_list))
print(priorities, type(priorities))
print(skills, type(skills))
print(task_details, type(task_details))


# ============================================================
# 5. TYPE HINTS
# ============================================================

# Type hints describe the expected data type of a variable.
# They improve readability and help IDEs and type checkers
# identify potential errors.
#
# Python does not automatically enforce these type hints.
#
# Real-world usage:
# FastAPI, enterprise applications and reusable functions.

print("\n========== 5. TYPE HINTS ==========")

task_id: int = 103
task_name: str = "Build Dashboard"
estimated_hours: float = 6.5
is_completed: bool = False

print(task_id)
print(task_name)
print(estimated_hours)
print(is_completed)


# ============================================================
# 6. STRING OPERATIONS
# ============================================================

# A string is a sequence of characters.
# Strings are immutable, meaning their characters cannot
# be modified directly.

print("\n========== 6. STRING OPERATIONS ==========")

task_title = "Develop Python API"

# Convert to uppercase.

print(task_title.upper())

# Convert to lowercase.

print(task_title.lower())

# Capitalize the first character.

print(task_title.capitalize())

# Capitalize each word.

print(task_title.title())

# Find the length of a string.

print("Length:", len(task_title))

# Replace text.

print(task_title.replace("Python", "FastAPI"))

# Check whether a string contains a word.

print("Python" in task_title)

# Split a string into a list.

print(task_title.split())

# Remove unnecessary whitespace.

user_input = "   Create New Task   "

print(user_input.strip())

# Check starting and ending characters.

print(task_title.startswith("Develop"))
print(task_title.endswith("API"))

# Find the position of a word.
# Returns -1 if the word is not found.

print(task_title.find("Python"))


# ============================================================
# 7. STRING INDEXING AND SLICING
# ============================================================

# Python indexing starts from zero.
# Negative indexing starts from the end of the string.
#
# Slicing syntax:
# string[start:stop:step]
#
# The stop position is excluded.

print("\n========== 7. STRING INDEXING ==========")

technology = "Python"

print(technology[0])       # P
print(technology[1])       # y
print(technology[-1])      # n
print(technology[0:3])     # Pyt
print(technology[:4])      # Pyth
print(technology[2:])      # thon
print(technology[::-1])    # nohtyP


# ============================================================
# 8. STRING FORMATTING
# ============================================================

# String formatting combines variables with text.
# f-strings are commonly used in modern Python development.

print("\n========== 8. STRING FORMATTING ==========")

task_id = 104
task_name = "Database Integration"
priority = "High"

# String concatenation.

print("Task: " + task_name)

# format() method.

print("Task ID: {}, Name: {}".format(task_id, task_name))

# f-string - commonly preferred in modern Python.

print(f"Task ID: {task_id}")
print(f"Task Name: {task_name}")
print(f"Priority: {priority}")

estimated_hours = 5.56789

# Display only two decimal places.

print(f"Estimated Hours: {estimated_hours:.2f}")


# ============================================================
# 9. ARITHMETIC OPERATORS
# ============================================================

# Arithmetic operators perform mathematical calculations.
#
# +  Addition
# -  Subtraction
# *  Multiplication
# /  Division
# // Floor division
# %  Modulus (remainder)
# ** Exponentiation

print("\n========== 9. ARITHMETIC OPERATORS ==========")

total_tasks = 10
completed_tasks = 4

print("Addition:", total_tasks + completed_tasks)
print("Subtraction:", total_tasks - completed_tasks)
print("Multiplication:", total_tasks * completed_tasks)
print("Division:", total_tasks / completed_tasks)
print("Floor Division:", total_tasks // completed_tasks)
print("Remainder:", total_tasks % completed_tasks)
print("Exponent:", total_tasks ** 2)

# Real-world example:
# Calculate pending tasks and completion percentage.

pending_tasks = total_tasks - completed_tasks

completion_percentage = (completed_tasks / total_tasks) * 100

print("Pending Tasks:", pending_tasks)
print(f"Completion Percentage: {completion_percentage:.2f}%")


# ============================================================
# 10. COMPARISON OPERATORS
# ============================================================

# Comparison operators compare two values.
# They return either True or False.
#
# == Equal to
# != Not equal to
# >  Greater than
# <  Less than
# >= Greater than or equal to
# <= Less than or equal to

print("\n========== 10. COMPARISON OPERATORS ==========")

total_tasks = 10
completed_tasks = 4

print(total_tasks == completed_tasks)
print(total_tasks != completed_tasks)
print(total_tasks > completed_tasks)
print(total_tasks < completed_tasks)
print(total_tasks >= completed_tasks)
print(total_tasks <= completed_tasks)

task_status = "Completed"

print(task_status == "Completed")


# ============================================================
# 11. LOGICAL OPERATORS
# ============================================================

# Logical operators combine or reverse conditions.
#
# and - Both conditions must be True.
# or  - At least one condition must be True.
# not - Reverses the Boolean value.
#
# Real-world usage:
# Determine whether a task requires immediate attention.

print("\n========== 11. LOGICAL OPERATORS ==========")

priority = "High"
status = "Pending"

print(priority == "High" and status == "Pending")
print(priority == "High" or status == "Completed")
print(not status == "Completed")

is_urgent = priority == "High" and status == "Pending"

print("Is Urgent:", is_urgent)


# ============================================================
# 12. ASSIGNMENT OPERATORS
# ============================================================

# Assignment operators assign or update variable values.
#
# =  Assign
# += Add and assign
# -= Subtract and assign
# *= Multiply and assign
# /= Divide and assign

print("\n========== 12. ASSIGNMENT OPERATORS ==========")

task_count = 10

task_count += 1
print("After Adding:", task_count)

task_count -= 2
print("After Removing:", task_count)

task_count *= 2
print("After Multiplication:", task_count)

task_count /= 2
print("After Division:", task_count)


# ============================================================
# 13. MEMBERSHIP OPERATORS
# ============================================================

# Membership operators check whether a value exists
# inside a collection.
#
# in
# not in

print("\n========== 13. MEMBERSHIP OPERATORS ==========")

valid_priorities = ["Low", "Medium", "High"]

print("High" in valid_priorities)
print("Critical" in valid_priorities)
print("Critical" not in valid_priorities)


# ============================================================
# 14. IDENTITY OPERATORS
# ============================================================

# Identity operators check whether two references point
# to the same object in memory.
#
# is
# is not
#
# == compares values.
# is compares object identity.
#
# Use 'is None' when checking for missing values.

print("\n========== 14. IDENTITY OPERATORS ==========")

assigned_to = None

print(assigned_to is None)
print(assigned_to is not None)

list_one = ["Python", "React"]
list_two = ["Python", "React"]
list_three = list_one

print(list_one == list_two)      # True
print(list_one is list_two)      # False
print(list_one is list_three)    # True


# ============================================================
# 15. CONDITIONAL STATEMENTS - IF, ELIF, ELSE
# ============================================================

# Conditional statements execute code based on conditions.
#
# if   - Checks the first condition.
# elif - Checks additional conditions.
# else - Executes when previous conditions are False.
#
# Python uses indentation to define code blocks.

print("\n========== 15. CONDITIONAL STATEMENTS ==========")

priority = "High"

if priority == "High":
    print("Handle this task immediately.")

elif priority == "Medium":
    print("Handle this task today.")

elif priority == "Low":
    print("Handle this task later.")

else:
    print("Invalid priority.")


# ============================================================
# 16. NESTED CONDITIONS
# ============================================================

# A nested condition is an if statement inside another
# if statement.
#
# Real-world usage:
# Check both task status and task priority.

print("\n========== 16. NESTED CONDITIONS ==========")

task_status = "Pending"
task_priority = "High"

if task_status == "Pending":

    if task_priority == "High":
        print("Urgent pending task.")

    else:
        print("Normal pending task.")

else:
    print("Task is not pending.")


# ============================================================
# 17. TERNARY OPERATOR
# ============================================================

# A ternary expression is a short form of if-else.
#
# Syntax:
# value_if_true if condition else value_if_false

print("\n========== 17. TERNARY OPERATOR ==========")

is_completed = True

status = "Completed" if is_completed else "Pending"

print(status)


# ============================================================
# 18. LISTS
# ============================================================

# A list is an ordered and mutable collection.
# Lists allow duplicate values.
#
# Mutable means that elements can be changed.
#
# Real-world usage:
# Store multiple tasks, users or project details.

print("\n========== 18. LISTS ==========")

tasks = [
    "Develop API",
    "Create Database",
    "Build Frontend"
]

print("All Tasks:", tasks)

# Access elements using indexing.

print("First Task:", tasks[0])
print("Last Task:", tasks[-1])

# Add an element to the end.

tasks.append("Deploy Application")

print("After Append:", tasks)

# Insert an element at a specific position.

tasks.insert(1, "Write Unit Tests")

print("After Insert:", tasks)

# Update an existing element.

tasks[0] = "Develop FastAPI"

print("After Update:", tasks)

# Remove an element by value.

tasks.remove("Create Database")

print("After Remove:", tasks)

# Remove and return the last element.

removed_task = tasks.pop()

print("Removed Task:", removed_task)

# Add multiple elements.

tasks.extend(["Code Review", "Documentation"])

print("After Extend:", tasks)

# Count the total number of elements.

print("Total Tasks:", len(tasks))

# Sort the list alphabetically.

tasks.sort()

print("Sorted Tasks:", tasks)

# Reverse the list.

tasks.reverse()

print("Reversed Tasks:", tasks)

# Create a shallow copy.

copied_tasks = tasks.copy()

print("Copied Tasks:", copied_tasks)

# List slicing.

print("First Two Tasks:", tasks[:2])

# Check whether an element exists.

print("Code Review" in tasks)


# ============================================================
# 19. TUPLES
# ============================================================

# A tuple is an ordered and immutable collection.
# Tuples allow duplicate values.
#
# Immutable means elements cannot be modified after creation.
#
# Real-world usage:
# Store fixed application configuration values.

print("\n========== 19. TUPLES ==========")

valid_priorities = ("Low", "Medium", "High")

print(valid_priorities)
print(valid_priorities[0])
print(valid_priorities[-1])

print("Total Priorities:", len(valid_priorities))

# Find the position of a value.

print(valid_priorities.index("High"))

# Count occurrences.

print(valid_priorities.count("High"))

# Tuple unpacking.

low, medium, high = valid_priorities

print(low)
print(medium)
print(high)

# A single-element tuple requires a trailing comma.

single_priority = ("High",)

print(type(single_priority))

# Invalid tuple modification:
# This would raise TypeError.

# valid_priorities[0] = "Critical"


# ============================================================
# 20. SETS
# ============================================================

# A set is a collection of unique elements.
# Sets do not support positional indexing.
# Duplicate values are automatically removed.
#
# Real-world usage:
# Store unique skills, task tags and technologies.

print("\n========== 20. SETS ==========")

technologies = {
    "Python",
    "React",
    "Node.js",
    "Python"
}

print("Unique Technologies:", technologies)

# Add an element.

technologies.add("MongoDB")

print("After Add:", technologies)

# Remove an element safely.
# discard() does not raise an error if the value is absent.

technologies.discard("React")

print("After Discard:", technologies)

# remove() raises KeyError if the value does not exist.

technologies.remove("Node.js")

print("After Remove:", technologies)

# Set operations.

backend_skills = {"Python", "FastAPI", "MongoDB"}

frontend_skills = {"React", "JavaScript", "MongoDB"}

# Union - all unique elements from both sets.

print("Union:", backend_skills | frontend_skills)

# Intersection - common elements.

print("Intersection:", backend_skills & frontend_skills)

# Difference - elements present only in the first set.

print("Difference:", backend_skills - frontend_skills)

# Symmetric difference - elements not shared by both sets.

print(
    "Symmetric Difference:",
    backend_skills ^ frontend_skills
)

# Remove duplicate values from a list.

duplicate_tasks = ["API", "UI", "API", "Database"]

unique_tasks = set(duplicate_tasks)

print("Unique Tasks:", unique_tasks)


# ============================================================
# 21. DICTIONARIES
# ============================================================

# A dictionary stores information using key-value pairs.
# Dictionaries are mutable.
# Keys must be unique and hashable.
#
# Real-world usage:
# Represent tasks, users, API responses and JSON-like data.

print("\n========== 21. DICTIONARIES ==========")

task = {
    "id": 101,
    "title": "Develop API",
    "priority": "High",
    "status": "Pending",
    "estimated_hours": 5
}

print("Task Details:", task)

# Access values using keys.

print(task["title"])
print(task["priority"])

# get() safely accesses a key.
# Returns the supplied default if the key does not exist.

print(task.get("assigned_to", "Unassigned"))

# Add a new key-value pair.

task["assigned_to"] = "Developer"

print("After Adding:", task)

# Update an existing value.

task["status"] = "Completed"

print("After Updating:", task)

# Update multiple values.

task.update({
    "priority": "Medium",
    "estimated_hours": 4
})

print("After Multiple Updates:", task)

# Remove a key and return its value.

removed_value = task.pop("estimated_hours")

print("Removed Value:", removed_value)

# Display all keys.

print("Keys:", task.keys())

# Display all values.

print("Values:", task.values())

# Display all key-value pairs.

print("Items:", task.items())

# Check whether a key exists.

print("title" in task)

# Iterate through a dictionary.

for key, value in task.items():
    print(f"{key}: {value}")


# ============================================================
# 22. LIST OF DICTIONARIES
# ============================================================

# A list of dictionaries is commonly used to represent
# multiple records.
#
# Real-world usage:
# Database records, REST API responses and task collections.

print("\n========== 22. LIST OF DICTIONARIES ==========")

tasks = [
    {
        "id": 1,
        "title": "Develop API",
        "priority": "High",
        "status": "Pending"
    },
    {
        "id": 2,
        "title": "Create Database",
        "priority": "Medium",
        "status": "Completed"
    },
    {
        "id": 3,
        "title": "Build Frontend",
        "priority": "High",
        "status": "Pending"
    }
]

print("All Tasks:", tasks)

# Access a particular task.

print("First Task:", tasks[0])

# Access a field from a particular task.

print("First Task Title:", tasks[0]["title"])

# Display every task.

for task in tasks:
    print(
        f"ID: {task['id']} | "
        f"Title: {task['title']} | "
        f"Status: {task['status']}"
    )


# ============================================================
# 23. FOR LOOP
# ============================================================

# A for loop iterates over a sequence or iterable.
#
# Real-world usage:
# Display tasks, process records and generate reports.

print("\n========== 23. FOR LOOP ==========")

task_names = [
    "Develop API",
    "Create Database",
    "Build Frontend"
]

for task_name in task_names:
    print(task_name)

# range() generates a sequence of numbers.
# The stop value is excluded.

for number in range(1, 6):
    print("Task Number:", number)

# enumerate() provides both the index and the value.

for index, task_name in enumerate(task_names, start=1):
    print(f"{index}. {task_name}")

# Loop through task dictionaries.

for task in tasks:
    print(task["title"])


# ============================================================
# 24. WHILE LOOP
# ============================================================

# A while loop executes repeatedly while its condition
# remains True.
#
# Always ensure that the condition can eventually become
# False to avoid an infinite loop.
#
# Real-world usage:
# Repeated processing and menu-driven applications.

print("\n========== 24. WHILE LOOP ==========")

task_number = 1

while task_number <= 5:

    print(f"Processing Task {task_number}")

    task_number += 1

print("All tasks processed.")


# ============================================================
# 25. BREAK STATEMENT
# ============================================================

# break immediately exits the current loop.
#
# Real-world usage:
# Stop searching after finding the required task.

print("\n========== 25. BREAK ==========")

for task in tasks:

    if task["id"] == 2:

        print("Task Found:", task)

        break


# ============================================================
# 26. CONTINUE STATEMENT
# ============================================================

# continue skips the remaining code in the current
# iteration and moves to the next iteration.
#
# Real-world usage:
# Skip completed tasks while processing pending tasks.

print("\n========== 26. CONTINUE ==========")

for task in tasks:

    if task["status"] == "Completed":
        continue

    print("Pending Task:", task["title"])


# ============================================================
# 27. PASS STATEMENT
# ============================================================

# pass is a placeholder that performs no operation.
#
# Real-world usage:
# Define a function or code block that will be implemented
# later.

print("\n========== 27. PASS ==========")

def future_ai_recommendation():
    pass

print("AI recommendation function reserved for future use.")


# ============================================================
# 28. FUNCTIONS
# ============================================================

# A function is a reusable block of code.
#
# Functions help:
# - Avoid duplicate code.
# - Improve readability.
# - Separate business logic.
# - Simplify testing.
#
# def is used to define a function.

print("\n========== 28. FUNCTIONS ==========")

def welcome_message():
    print("Welcome to Smart Task Manager")


# Call the function.

welcome_message()


# ============================================================
# 29. FUNCTIONS WITH PARAMETERS
# ============================================================

# Parameters are variables declared in a function definition.
# Arguments are actual values passed when calling a function.

print("\n========== 29. FUNCTION PARAMETERS ==========")

def display_task(task_name, priority):

    print(f"Task: {task_name}")
    print(f"Priority: {priority}")


display_task("Develop API", "High")

display_task("Build Frontend", "Medium")


# ============================================================
# 30. FUNCTIONS WITH RETURN VALUES
# ============================================================

# return sends a value back to the function caller.
#
# Unlike print(), return allows the result to be reused
# elsewhere in the application.

print("\n========== 30. RETURN VALUES ==========")

def calculate_pending_tasks(total, completed):

    return total - completed


pending = calculate_pending_tasks(10, 4)

print("Pending Tasks:", pending)


# ============================================================
# 31. DEFAULT PARAMETERS
# ============================================================

# Default parameters provide a value when the caller
# does not supply an argument.

print("\n========== 31. DEFAULT PARAMETERS ==========")

def create_task(title, priority="Medium"):

    return {
        "title": title,
        "priority": priority,
        "status": "Pending"
    }


task_one = create_task("Develop API")

task_two = create_task("Deploy Application", "High")

print(task_one)
print(task_two)


# ============================================================
# 32. KEYWORD ARGUMENTS
# ============================================================

# Keyword arguments explicitly identify parameter names.
# They make function calls easier to understand.

print("\n========== 32. KEYWORD ARGUMENTS ==========")

task = create_task(
    title="Write Unit Tests",
    priority="High"
)

print(task)


# ============================================================
# 33. FUNCTIONS WITH TYPE HINTS
# ============================================================

# Type hints describe expected argument and return types.
#
# Real-world usage:
# FastAPI endpoints and production business logic.

print("\n========== 33. FUNCTION TYPE HINTS ==========")

def calculate_completion(
    total: int,
    completed: int
) -> float:

    # Prevent division by zero.

    if total == 0:
        return 0.0

    return (completed / total) * 100


percentage = calculate_completion(10, 4)

print(f"Completion: {percentage:.2f}%")


# ============================================================
# 34. FUNCTION DOCSTRINGS
# ============================================================

# A docstring describes what a function does.
# It is written inside triple quotes immediately after
# the function definition.
#
# Professional developers use docstrings to document
# reusable functions.

print("\n========== 34. DOCSTRINGS ==========")

def get_task_status(is_completed: bool) -> str:
    """
    Return the status of a task based on its completion flag.

    Args:
        is_completed: Whether the task is completed.

    Returns:
        Completed or Pending.
    """

    if is_completed:
        return "Completed"

    return "Pending"


print(get_task_status(True))
print(get_task_status(False))


# ============================================================
# 35. VARIABLE SCOPE
# ============================================================

# Scope determines where a variable can be accessed.
#
# Global variable:
# Declared outside a function.
#
# Local variable:
# Declared inside a function.

print("\n========== 35. VARIABLE SCOPE ==========")

project_name = "Smart Task Manager"


def show_project():

    developer_name = "Python Developer"

    print("Project:", project_name)
    print("Developer:", developer_name)


show_project()

print(project_name)

# developer_name is local to show_project().
# Accessing it outside the function raises NameError.

# print(developer_name)


# ============================================================
# 36. TYPE CONVERSION
# ============================================================

# Type conversion converts one data type into another.
#
# int()   - Convert to integer.
# float() - Convert to float.
# str()   - Convert to string.
# bool()  - Convert to Boolean.
#
# Real-world usage:
# Convert form inputs and API request values.

print("\n========== 36. TYPE CONVERSION ==========")

task_id = "101"

converted_id = int(task_id)

print(converted_id)
print(type(converted_id))

estimated_hours = "5.5"

converted_hours = float(estimated_hours)

print(converted_hours)
print(type(converted_hours))

total_tasks = 10

converted_string = str(total_tasks)

print(converted_string)
print(type(converted_string))

print(bool(1))          # True
print(bool(0))          # False
print(bool(""))         # False
print(bool("Python"))   # True

# Important:
# Any non-empty string is True, even the string "False".

print(bool("False"))    # True


# ============================================================
# 37. USER INPUT
# ============================================================

# input() accepts information from the user.
# It always returns a string.
#
# Real-world usage:
# Command-line applications and interactive task creation.
#
# These examples are commented out so that the complete
# practice program can run without waiting for user input.
#
# Remove the comments to practice interactive input.

print("\n========== 37. USER INPUT ==========")

# task_title = input("Enter task title: ")
# task_priority = input("Enter priority: ")

# print("Task Title:", task_title)
# print("Priority:", task_priority)

# Convert numeric input into an integer.

# task_id = int(input("Enter task ID: "))
# print("Task ID:", task_id)

print("Uncomment the input examples to practice user input.")


# ============================================================
# 38. BASIC EXCEPTION HANDLING
# ============================================================

# Exceptions are errors that occur while a program runs.
#
# try     - Contains code that might fail.
# except  - Handles a specific error.
# else    - Executes when no exception occurs.
# finally - Executes regardless of whether an error occurs.
#
# Real-world usage:
# Handle invalid user input and unexpected application errors.

print("\n========== 38. EXCEPTION HANDLING ==========")

try:

    task_id = int("ABC")

    print(task_id)

except ValueError:

    print("Invalid task ID. Please enter a number.")


# Handle division by zero.

try:

    total_tasks = 0
    completed_tasks = 5

    percentage = completed_tasks / total_tasks

    print(percentage)

except ZeroDivisionError:

    print("Total tasks cannot be zero.")


# Complete try-except-else-finally example.

try:

    estimated_hours = float("5.5")

except ValueError:

    print("Invalid estimated hours.")

else:

    print("Valid Estimated Hours:", estimated_hours)

finally:

    print("Validation process completed.")


# ============================================================
# 39. LIST COMPREHENSIONS
# ============================================================

# List comprehensions provide a concise way to create lists.
#
# Syntax:
# [expression for item in iterable if condition]
#
# Real-world usage:
# Filter tasks based on status, priority or assigned user.

print("\n========== 39. LIST COMPREHENSIONS ==========")

tasks = [
    {
        "id": 1,
        "title": "Develop API",
        "priority": "High",
        "status": "Pending"
    },
    {
        "id": 2,
        "title": "Create Database",
        "priority": "Medium",
        "status": "Completed"
    },
    {
        "id": 3,
        "title": "Build Frontend",
        "priority": "High",
        "status": "Pending"
    }
]

# Traditional approach.

pending_tasks = []

for task in tasks:

    if task["status"] == "Pending":

        pending_tasks.append(task)

print("Traditional Approach:", pending_tasks)

# List comprehension approach.

pending_tasks = [
    task
    for task in tasks
    if task["status"] == "Pending"
]

print("Pending Tasks:", pending_tasks)

# Filter high-priority tasks.

high_priority_tasks = [
    task
    for task in tasks
    if task["priority"] == "High"
]

print("High Priority Tasks:", high_priority_tasks)

# Extract only task titles.

task_titles = [
    task["title"]
    for task in tasks
]

print("Task Titles:", task_titles)

# Filter using multiple conditions.

urgent_tasks = [
    task
    for task in tasks
    if task["priority"] == "High"
    and task["status"] == "Pending"
]

print("Urgent Tasks:", urgent_tasks)


# ============================================================
# 40. MINI PRACTICAL EXERCISE - TASK SUMMARY
# ============================================================

# Combine everything learned today:
#
# Variables
# Lists
# Dictionaries
# Conditions
# Loops
# Functions
# Operators
# Type hints
# List comprehensions
# String formatting
#
# This is a learning exercise, not our actual task service.

print("\n========== 40. TASK SUMMARY EXERCISE ==========")

sample_tasks = [
    {
        "id": 101,
        "title": "Develop API",
        "priority": "High",
        "status": "Completed"
    },
    {
        "id": 102,
        "title": "Create Database",
        "priority": "Medium",
        "status": "Pending"
    },
    {
        "id": 103,
        "title": "Build Frontend",
        "priority": "High",
        "status": "Pending"
    },
    {
        "id": 104,
        "title": "Write Unit Tests",
        "priority": "Low",
        "status": "Completed"
    }
]


def generate_task_summary(task_list: list) -> dict:
    """
    Generate a summary of task management statistics.
    """

    total = len(task_list)

    completed = len([
        task
        for task in task_list
        if task["status"] == "Completed"
    ])

    pending = len([
        task
        for task in task_list
        if task["status"] == "Pending"
    ])

    high_priority = len([
        task
        for task in task_list
        if task["priority"] == "High"
    ])

    urgent = len([
        task
        for task in task_list
        if task["priority"] == "High"
        and task["status"] == "Pending"
    ])

    completion_percentage = (
        (completed / total) * 100
        if total > 0
        else 0.0
    )

    return {
        "total_tasks": total,
        "completed_tasks": completed,
        "pending_tasks": pending,
        "high_priority_tasks": high_priority,
        "urgent_tasks": urgent,
        "completion_percentage": completion_percentage
    }


# Call the function.

summary = generate_task_summary(sample_tasks)

# Display the final task summary.

print("\nSMART TASK MANAGER - TASK REPORT")

print("----------------------------------")

print(f"Total Tasks: {summary['total_tasks']}")

print(f"Completed Tasks: {summary['completed_tasks']}")

print(f"Pending Tasks: {summary['pending_tasks']}")

print(f"High Priority Tasks: {summary['high_priority_tasks']}")

print(f"Urgent Tasks: {summary['urgent_tasks']}")

print(
    f"Completion Percentage: "
    f"{summary['completion_percentage']:.2f}%"
)

print("----------------------------------")


# ============================================================
# END OF DAY 2 PYTHON FUNDAMENTALS
# ============================================================

print("\n==========================================")
print("DAY 2 PYTHON FUNDAMENTALS COMPLETED")
print("Next Step: Implement Task Service")
print("==========================================")