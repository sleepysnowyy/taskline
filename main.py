from tasks import Task
from tasks import TaskManager
import sys

taskmanager = TaskManager([])


def add_task(name, desc):
    new_task = Task(name, desc)
    taskmanager.add_task(new_task)


def main():
    if len(sys.argv) != 3:
        print("Usage: <command> <string>")
        sys.exit(1)

    if sys.argv[1] == "add" and len(sys.argv) == 3:
        add_task(sys.argv[2], "")

    if sys.argv[1] == "list" and len(taskmanager.get_tasks()) != 0:
        print(taskmanager)


main()
