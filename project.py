import csv


def main():
    tasks = load_tasks()

    while True:
        print("\nHi, welcome to Tasks!")
        print("1. Add task")
        print("2. Mark task as complete")
        print("3. View tasks")
        print("4. Delete task")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter the task please: ")
            try:
                add_task(tasks, title)
                save_tasks(tasks)
                print("Task added successfully!")
            except ValueError as err:
                print(err)

        elif choice == "2":
            incomplete = [t for t in tasks if not t["complete"]]
            if not incomplete:
                print("There are no incomplete tasks.")
                continue
            for i, t in enumerate(incomplete):
                print(f"{i + 1}- {t['task']}")
            try:
                number = int(input("Choose the task number to complete: "))
                done_task = complete_task(tasks, number)
                save_tasks(tasks)
                print(f"Completed: {done_task['task']}")
            except (ValueError, IndexError):
                print(f"Please enter a valid number from 1 to {len(incomplete)}.")

        elif choice == "3":
            print(format_tasks(tasks))

        elif choice == "4":
            if not tasks:
                print("No tasks to delete.")
                continue
            print(format_tasks(tasks))
            try:
                number = int(input("Choose the task number to delete: "))
                removed = delete_task(tasks, number)
                save_tasks(tasks)
                print(f"Deleted: {removed['task']}")
            except (ValueError, IndexError):
                print(f"Please enter a valid number from 1 to {len(tasks)}.")

        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, please enter a number from 1 to 5.")


def load_tasks(filename="tasks.csv"):
    tasks = []
    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                tasks.append(
                    {
                        "task": row["task"],
                        "complete": row["complete"] == "True",
                    }
                )
    except FileNotFoundError:
        pass
    return tasks


def save_tasks(tasks_list, filename="tasks.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["task", "complete"])
        writer.writeheader()
        writer.writerows(tasks_list)


def add_task(tasks_list, title):
    clean_title = title.strip()
    if not clean_title:
        raise ValueError("Task cannot be empty.")
    task_info = {"task": clean_title, "complete": False}
    tasks_list.append(task_info)
    return task_info


def complete_task(tasks_list, task_number):
    incomplete = [t for t in tasks_list if not t["complete"]]
    if task_number < 1 or task_number > len(incomplete):
        raise IndexError("Task number out of range.")
    selected = incomplete[task_number - 1]
    selected["complete"] = True
    return selected


def delete_task(tasks_list, task_number):
    if task_number < 1 or task_number > len(tasks_list):
        raise IndexError("Task number out of range.")
    return tasks_list.pop(task_number - 1)


def format_tasks(tasks_list):
    if not tasks_list:
        return "No tasks yet."

    lines = []
    done_count = 0
    for i, task in enumerate(tasks_list):
        if task["complete"]:
            status = "✔️"
            done_count += 1
        else:
            status = "✖️"
        lines.append(f"{i + 1}. {task['task']} {status}")

    lines.append(f"Progress: {done_count}/{len(tasks_list)} completed")
    return "\n".join(lines)


if __name__ == "__main__":
    main()
