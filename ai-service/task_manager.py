# ==========================================================
# SMART TASK MANAGER
# DAY 2 - SECTIONS 31 TO 38
# FILE: task_manager.py
# ==========================================================


# Import task service functions

from services.task_service import (
    create_task,
    get_all_tasks,
    get_task_by_id,
    update_task,
    delete_task,
    complete_task,
    search_tasks,
    filter_by_priority,
    get_task_statistics,

    # Section 38: Additional functions
    assign_task,
    get_completed_tasks,
    sort_tasks_by_priority,
    get_employee_workload,
    reopen_task
)


# ==========================================================
# DISPLAY MENU
# ==========================================================

def display_menu():

    print("\n" + "=" * 45)
    print("        SMART TASK MANAGER")
    print("=" * 45)

    print("1. Create Task")
    print("2. View All Tasks")
    print("3. View Task by ID")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Complete Task")
    print("7. Search Tasks")
    print("8. Filter by Priority")
    print("9. Task Statistics")

    # Section 38: Additional menu options

    print("10. Assign Task")
    print("11. View Completed Tasks")
    print("12. Sort Tasks by Priority")
    print("13. Employee Workload")
    print("14. Reopen Task")
    print("15. Exit")

    print("=" * 45)


# ==========================================================
# DISPLAY TASKS
# ==========================================================

def display_tasks(task_list):

    if not task_list:
        print("\nNo tasks found.")
        return

    for task in task_list:

        print("\n" + "-" * 35)

        print(f"ID: {task['id']}")
        print(f"Title: {task['title']}")
        print(f"Description: {task['description']}")
        print(f"Priority: {task['priority']}")
        print(f"Status: {task['status']}")

        # Section 38: Display assigned employee

        print(
            f"Assigned To: "
            f"{task.get('assigned_to') or 'Unassigned'}"
        )


# ==========================================================
# MAIN APPLICATION
# ==========================================================

def main():

    while True:

        display_menu()

        choice = input(
            "\nEnter your choice: "
        ).strip()

        try:

            # ==============================================
            # OPTION 1: CREATE TASK
            # ==============================================

            if choice == "1":

                title = input("Enter task title: ")

                description = input(
                    "Enter description: "
                )

                priority = input(
                    "Enter priority (Low/Medium/High): "
                )

                task = create_task(
                    title,
                    description,
                    priority
                )

                print("\nTask created successfully!")
                display_tasks([task])


            # ==============================================
            # OPTION 2: VIEW ALL TASKS
            # ==============================================

            elif choice == "2":

                display_tasks(get_all_tasks())


            # ==============================================
            # OPTION 3: VIEW TASK BY ID
            # ==============================================

            elif choice == "3":

                task_id = int(
                    input("Enter task ID: ")
                )

                task = get_task_by_id(task_id)

                if task is not None:
                    display_tasks([task])
                else:
                    print("Task not found.")


            # ==============================================
            # OPTION 4: UPDATE TASK
            # ==============================================

            elif choice == "4":

                task_id = int(
                    input("Enter task ID: ")
                )

                if get_task_by_id(task_id) is None:
                    print("Task not found.")
                    continue

                title = input("Enter new title: ")

                description = input(
                    "Enter new description: "
                )

                priority = input(
                    "Enter new priority: "
                )

                task = update_task(
                    task_id,
                    title,
                    description,
                    priority
                )

                if task is not None:
                    print("Task updated successfully!")
                    display_tasks([task])
                else:
                    print("Task not found.")


            # ==============================================
            # OPTION 5: DELETE TASK
            # ==============================================

            elif choice == "5":

                task_id = int(
                    input("Enter task ID: ")
                )

                confirmation = input(
                    "Delete this task? (y/n): "
                ).strip().lower()

                if confirmation == "y":

                    if delete_task(task_id):
                        print("Task deleted successfully!")
                    else:
                        print("Task not found.")

                else:
                    print("Deletion cancelled.")


            # ==============================================
            # OPTION 6: COMPLETE TASK
            # ==============================================

            elif choice == "6":

                task_id = int(
                    input("Enter task ID: ")
                )

                task = complete_task(task_id)

                if task is not None:
                    print("Task marked as completed!")
                else:
                    print("Task not found.")


            # ==============================================
            # OPTION 7: SEARCH TASKS
            # ==============================================

            elif choice == "7":

                keyword = input(
                    "Enter search keyword: "
                )

                results = search_tasks(keyword)

                display_tasks(results)


            # ==============================================
            # OPTION 8: FILTER BY PRIORITY
            # ==============================================

            elif choice == "8":

                priority = input(
                    "Enter priority: "
                )

                results = filter_by_priority(
                    priority
                )

                display_tasks(results)


            # ==============================================
            # OPTION 9: TASK STATISTICS
            # ==============================================

            elif choice == "9":

                stats = get_task_statistics()

                print("\n===== TASK ANALYTICS =====")

                print(
                    f"Total Tasks: {stats['total_tasks']}"
                )

                print(
                    f"Completed: {stats['completed_tasks']}"
                )

                print(
                    f"Pending: {stats['pending_tasks']}"
                )

                print(
                    "High Priority Pending: "
                    f"{stats['high_priority_pending']}"
                )

                print(
                    "Completion Rate: "
                    f"{stats['completion_rate']}%"
                )


            # ==============================================
            # SECTION 38: ADDITIONAL MENU FUNCTIONALITY
            # ==============================================


            # ==============================================
            # OPTION 10: ASSIGN TASK TO EMPLOYEE
            # ==============================================

            elif choice == "10":

                task_id = int(
                    input("Enter task ID: ")
                )

                employee = input(
                    "Enter employee name: "
                )

                task = assign_task(
                    task_id,
                    employee
                )

                if task is not None:
                    print("Task assigned successfully!")
                else:
                    print("Task not found.")


            # ==============================================
            # OPTION 11: VIEW COMPLETED TASKS
            # ==============================================

            elif choice == "11":

                display_tasks(get_completed_tasks())


            # ==============================================
            # OPTION 12: SORT TASKS BY PRIORITY
            # ==============================================

            elif choice == "12":

                display_tasks(sort_tasks_by_priority())


            # ==============================================
            # OPTION 13: EMPLOYEE WORKLOAD
            # ==============================================

            elif choice == "13":

                workload = get_employee_workload()

                if not workload:
                    print("No assigned pending tasks.")

                for employee, count in workload.items():

                    print(
                        f"{employee}: {count} pending tasks"
                    )


            # ==============================================
            # OPTION 14: REOPEN TASK
            # ==============================================

            elif choice == "14":

                task_id = int(
                    input("Enter task ID: ")
                )

                task = reopen_task(task_id)

                if task is not None:
                    print("Task reopened successfully!")
                else:
                    print("Task not found.")


            # ==============================================
            # OPTION 15: EXIT APPLICATION
            # ==============================================

            elif choice == "15":

                print(
                    "Thank you for using Smart Task Manager!"
                )

                break


            # ==============================================
            # HANDLE INVALID MENU CHOICES
            # ==============================================

            else:

                print(
                    "Invalid choice. Please try again."
                )


        # ==============================================
        # EXCEPTION HANDLING
        # ==============================================

        except ValueError as error:

            print(f"Error: {error}")


# ==========================================================
# APPLICATION ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    main()


# ==========================================================
# END OF TASK MANAGER
# ==========================================================