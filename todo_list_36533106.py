# Task management program

def display_menu():
    # Display menu options.
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Done")
    print("5. View Pending Tasks")
    print("6. View Done Tasks")
    print("7. Edit Task Description")
    print("8. Exit")


def add_task(tasks):
    """
        Function to add tasks
    """
    task_description = input("Enter the task: ").strip()
    # Edge case: Check if input is empty.
    if not task_description:
        print("\nTask description cannot be empty.")
        return

    # Edge case: Check if task already exists
    for task in tasks:
        if task['description'].lower() == task_description.lower():
            print("\nThere is already a task with the same description.")
            return
    # Append the new task with a default status of Pending
    tasks.append({"description": task_description, "status": "Pending"})
    print(f'Task "{task_description}" has been added.')


def view_all_tasks(tasks):
    """
        View all tasks
    """
    # Edge case: Check if there are any tasks.
    if not tasks:
        print("\nYour task list is empty.")
    else:
        print("\nYour Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task['description']} - {task['status']}")


def delete_task(tasks):
    """
        Delete tasks
    """
    # Edge case: Check if there are any tasks.
    if not tasks:
        print("\nYour task list is empty.")
    else:
        print("\nYour Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task['description']} - {task['status']}")
        try:
            task_number_input = input("Enter the task number to delete: ")
            # Edge case: Check if input is empty.
            if not task_number_input:
                print("\nNo input provided. Please enter a valid task number.")
                return

            task_number = int(task_number_input)
            if 1 <= task_number <= len(tasks):
                removed_task = tasks.pop(task_number - 1)
                print(f'Task "{removed_task["description"]}" has been deleted.')
            else:
                # Edge case: Check if task number entered exist.
                print("\nInvalid task number.")
        except ValueError:
            # Edge case: Check for valid input from user.
            print("\nInvalid input. Please enter a number.")


def mark_task_as_done(tasks):
    """
    Mark a pending task as done
    """
    # Edge case: Check if there are any tasks.
    if not tasks:
        print("\nYour task list is empty.")
        return

    # Show only pending tasks
    pending_tasks = [task for task in tasks if task["status"] == "Pending"]
    if not pending_tasks:
        # Edge case: Check if there are any pending tasks.
        print("\nAll tasks are already marked as done.")
        return

    print("\nPending Tasks:")
    for idx, task in enumerate(pending_tasks, start=1):
        print(f"{idx}. {task['description']}")

    try:
        task_number_input = input("Enter the task number to mark as done: ")
        if not task_number_input:
            # Edge case: Check if input is empty.
            print("\nNo input provided. Please enter a valid task number.")
            return

        task_number = int(task_number_input)

        if 1 <= task_number <= len(pending_tasks):
            task_to_update = pending_tasks[task_number - 1]
            task_to_update["status"] = "Done"
            print(f'Task "{task_to_update["description"]}" has been marked as done.')
        else:
            # Edge case: Check if task number entered exist.
            print("\nInvalid task number. Please select a valid number from the list.")
    # Edge case: Check for valid input from user.
    except ValueError:
        print("\nInvalid input. Please enter a number.")


def view_pending_tasks(tasks):
    """
        View tasks that are currently pending
    """
    # Edge case: Check if there are any tasks.
    if not tasks:
        print("\nYour task list is empty.")
    else:
        pending_tasks = [task for task in tasks if task["status"] == "Pending"]
        # Edge case: Check if there are any pending tasks.
        if not pending_tasks:
            print("\nNo pending tasks.")
        else:
            print("\nPending Tasks:")
        for idx, task in enumerate(pending_tasks, start=1):
            print(f"{idx}. {task['description']}")


def view_done_tasks(tasks):
    """
        View tasks that are currently done
    """
    # Edge case: Check if there are any tasks.
    if not tasks:
        print("\nYour task list is empty.")
    else:
        done_tasks = [task for task in tasks if task["status"] == "Done"]
        # Edge case: Check if there are any done tasks.
        if not done_tasks:
            print("\nNo tasks that are done.")
        else:
            print("\nDone Tasks:")
        for idx, task in enumerate(done_tasks, start=1):
            print(f"{idx}. {task['description']}")


def edit_task_description(tasks):
    """
        Edit task's description
    """
    # Edge case: Check if there are any tasks.
    if not tasks:
        print("\nYour task list is empty.")
    else:
        print("\nYour Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task['description']} - {task['status']}")
        try:
            task_number_input = input("Enter the task number to edit: ")
            # Edge case: Check if input is empty.
            if not task_number_input:
                print("\nNo input provided. Please enter a valid task number.")
                return

            task_number = int(task_number_input)
            if 1 <= task_number <= len(tasks):
                new_description = input("Enter the new description: ").strip()
                if new_description:
                    # Edge case: Check if the new description is unique
                    for task in tasks:
                        if task['description'].lower() == new_description.lower():
                            print("\nThere is already a task with the same description.")
                            return
                    old_description = tasks[task_number - 1]["description"]
                    tasks[task_number - 1]["description"] = new_description
                    print(f'Task "{old_description}" has been updated to "{new_description}".')
                else:
                    # Edge case: Check if new task description is empty.
                    print("\nTask description cannot be empty.")
            else:
                # Edge case: Check if task number entered exist.
                print("\nInvalid task number.")
        # Edge case: Check for valid input from user.
        except ValueError:
            print("\nInvalid input. Please enter a number.")


def main():
    """
    Main function of program
    """
    tasks = []  # Initialize an empty task list
    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice (1-8): "))
            if choice == 1:
                add_task(tasks)
            elif choice == 2:
                view_all_tasks(tasks)
            elif choice == 3:
                delete_task(tasks)
            elif choice == 4:
                mark_task_as_done(tasks)
            elif choice == 5:
                view_pending_tasks(tasks)
            elif choice == 6:
                view_done_tasks(tasks)
            elif choice == 7:
                edit_task_description(tasks)
            elif choice == 8:
                print("Exiting Task Manager. Goodbye!")
                break
            else:
                # Edge case: Check if input is from 1 to 8.
                print("\nInvalid choice. Please select a number between 1 and 8.")
        # Edge case: Check for valid input from user.
        except ValueError:
            print("\nInvalid input. Please enter a number.")


main()
