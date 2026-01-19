from src.services.task_repository import TaskRepository

def print_menu():
    print("\n--- To-Do List Menu ---")
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark a task as complete")
    print("4. Update a task")
    print("5. Delete a task")
    print("6. Exit")
    print("-----------------------")

def main():
    task_repo = TaskRepository()

    while True:
        print_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            description = input("Enter the task description: ")
            if description:
                task = task_repo.add_task(description)
                print(f"Task '{task.description}' added with ID {task.id}.")
            else:
                print("Task description cannot be empty.")
        elif choice == '2':
            tasks = task_repo.get_all_tasks()
            if not tasks:
                print("No tasks found.")
            else:
                print("\n--- Your Tasks ---")
                for task in tasks:
                    status = "Complete" if task.is_complete else "Pending"
                    print(f"ID: {task.id}, Description: {task.description}, Status: {status}")
                print("------------------")
        elif choice == '3':
            try:
                task_id = int(input("Enter the ID of the task to mark as complete: "))
                task = task_repo.mark_task_complete(task_id)
                if task:
                    print(f"Task {task_id} marked as complete.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '4':
            try:
                task_id = int(input("Enter the ID of the task to update: "))
                new_description = input("Enter the new description: ")
                if new_description:
                    task = task_repo.update_task(task_id, new_description)
                    if task:
                        print(f"Task {task_id} updated.")
                    else:
                        print(f"Task with ID {task_id} not found.")
                else:
                    print("Task description cannot be empty.")
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '5':
            try:
                task_id = int(input("Enter the ID of the task to delete: "))
                if task_repo.delete_task(task_id):
                    print(f"Task {task_id} deleted.")
                else:
                    print(f"Task with ID {task_id} not found.")
            except ValueError:
                print("Invalid ID. Please enter a number.")
        elif choice == '6':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 6.")

if __name__ == "__main__":
    main()

