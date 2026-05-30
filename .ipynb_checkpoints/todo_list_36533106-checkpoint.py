# Task management program
def display_menu():
    print("\nTask Manager")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Delete Task")
    print("4. Mark Task as Done")
    print("5. View Pending Tasks")
    print("6. Edit Task Description")
    print("7. Exit")


def add_task(tasks):
    """
        Function to add tasks
    """
    task_description = input("Enter the task: ").strip()
    if not task_description:
        print("Task description cannot be empty.")
        return

    # Check if task already exists
    for task in tasks:
        if task['description'].lower() == task_description.lower():
            print("There is already a task with the same description.")
            return

    tasks.append({"description": task_description, "status": "Pending"})
    print(f'Task "{task_description}" has been added.')


def view_all_tasks(tasks):
    """
        View all tasks
    """
    if not tasks:
        print("Your task list is empty.")
    else:
        print("Your Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task['description']} - {task['status']}")


def delete_task(tasks):
    """
        Delete tasks
    """
    if not tasks:
        print("Your task list is empty.")
    else:
        print("Your Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task['description']} - {task['status']}")
        try:
            task_number_input = input("Enter the task number to delete: ")
            if not task_number_input:
                print("No input provided. Please enter a valid task number.")
                return

            task_number = int(task_number_input)
            if 1 <= task_number <= len(tasks):
                removed_task = tasks.pop(task_number - 1)
                print(f'Task "{removed_task["description"]}" has been deleted.')
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def mark_task_as_done(tasks):
    """
        Mark task as done
    """
    if not tasks:
        print("Your task list is empty.")
    else:
        print("Your Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task['description']} - {task['status']}")
        try:
            task_number_input = input("Enter the task number to mark as done: ")
            if not task_number_input:
                print("No input provided. Please enter a valid task number.")
                return

            task_number = int(task_number_input)
            if 1 <= task_number <= len(tasks):
                tasks[task_number - 1]["status"] = "Done"
                print(f'Task "{tasks[task_number - 1]["description"]}" has been marked as done.')
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def view_pending_tasks(tasks):
    """
        View tasks that are currently pending
    """
    if not tasks:
        print("Your task list is empty.")
    else:
        pending_tasks = [task for task in tasks if task["status"] == "Pending"]
        if not pending_tasks:
            print("No pending tasks.")
        else:
            print("Pending Tasks:")
        for idx, task in enumerate(pending_tasks, start=1):
            print(f"{idx}. {task['description']}")


def edit_task_description(tasks):
    """
        Edit function of program
    """
    if not tasks:
        print("Your task list is empty.")
    else:
        print("Your Tasks:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task['description']} - {task['status']}")
        try:
            task_number_input = input("Enter the task number to edit: ")
            if not task_number_input:
                print("No input provided. Please enter a valid task number.")
                return

            task_number = int(task_number_input)
            if 1 <= task_number <= len(tasks):
                new_description = input("Enter the new description: ").strip()
                if new_description:
                    old_description = tasks[task_number - 1]["description"]
                    tasks[task_number - 1]["description"] = new_description
                    print(f'Task "{old_description}" has been updated to "{new_description}".')
                else:
                    print("Task description cannot be empty.")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """
    Main function of program
    """
    tasks = []
    while True:
        display_menu()
        try:
            choice = int(input("Enter your choice (1-7): "))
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
                edit_task_description(tasks)
            elif choice == 7:
                print("Exiting Task Manager. Goodbye!")
                break
            else:
                print("Invalid choice. Please select a number between 1 and 7.")
        except ValueError:
            print("Invalid input. Please enter a number.")


main()
