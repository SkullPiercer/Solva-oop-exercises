# Создайте класс ToDoList, у которого:
# есть атрибут tasks (список строк);
# есть метод add_task(task) — добавляет задачу;
# есть метод show_tasks() — возвращает задачи,
# разделённые переносом строки;
# есть метод remove_task(task) —
# удаляет задачу, если она есть в списке,
# иначе ничего не делает.


class ToDoList:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        self.tasks.append(task)

    def show_tasks(self):
        return "\n".join(self.tasks)

    def remove_task(self, task):
        if task in self.tasks:
            self.tasks.remove(task)
