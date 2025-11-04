class Task:
    def __init__(self, name, desc):
        self.name = name
        self.desc = desc
        self.is_done = False

    def to_dict(self):
        return {"name": self.name, "desc": self.desc}

    def __str__(self) -> str:
        return f"name: {self.name} desc: {self.desc}"


class TaskManager:
    def __init__(self, tasks: list):
        self.__tasks = tasks

    def add_task(self, task):
        self.__tasks.append(task)

    def get_tasks(self):
        return self.__tasks

    def __str__(self) -> str:
        rtr_string = ""
        for task in self.__tasks:
            rtr_string += f"name: {task.name} desc: {task.desc} \n"
        return rtr_string
