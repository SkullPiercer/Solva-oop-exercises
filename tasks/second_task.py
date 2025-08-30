# Создайте класс Timer, у которого есть метод start() и stop().
# Метод start() сохраняет текущую дату и время начала
# (используйте datetime.datetime.now()),
# а метод stop() — текущее время окончания
# и возвращает разницу в секундах.
# Если не вызывать start(), stop() должен вернуть None.

from datetime import datetime


class Timer:
    def __init__(self):
        self.start_time = None

    def start(self):
        self.start_time = datetime.now()

    def stop(self):
        if self.start_time is None:
            return None
        end_time = datetime.now()
        diff = end_time - self.start_time
        return diff.total_seconds()
