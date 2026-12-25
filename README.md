# TaskFlow (Tasks CLI)

#### Video Demo: <URL HERE>

#### Description:

TaskFlow is a command-line task manager written in Python. It lets users add tasks, mark incomplete tasks as completed, view all tasks with completion progress, delete tasks, and save everything automatically to a local CSV file (`tasks.csv`).

### Files

- `project.py`: Contains the main interactive menu (`main`) along with helper functions:
  - `load_tasks(filename="tasks.csv")`: Loads saved tasks from CSV, returning an empty list if the file does not exist yet.
  - `save_tasks(tasks_list, filename="tasks.csv")`: Writes all tasks and their completion status to CSV.
  - `add_task(tasks_list, title)`: Validates non-empty input and adds a new task dictionary.
  - `complete_task(tasks_list, task_number)`: Marks the selected incomplete task as complete.
  - `delete_task(tasks_list, task_number)`: Removes the selected task from the list.
  - `format_tasks(tasks_list)`: Formats all tasks with completion icons and a progress counter.
- `test_project.py`: Contains `pytest` unit tests (`test_add_task`, `test_complete_task`, `test_delete_task`, `test_format_tasks`).
- `requirements.txt`: Lists `pytest` for running the test suite.
