# Необходимо реализовать класс WeatherLog, который будет хранить
# данные о температуре воздуха в разные дни недели и предоставлять
# простые методы для работы с этими данными.

# Что должен делать класс:
# Хранить температуры:
# Для каждого дня недели (например, "Monday", "Tuesday", "Wednesday" и т.д.)
# нужно сохранить температуру воздуха.
# Температура — это число (например, 20.5, 15, -3).

# Метод add_temperature(day, temp) — добавляет или обновляет температуру для
# указанного дня.
# day — строка с названием дня, например, "Monday"
# temp — число с температурой в этот день
# Если температура для этого дня уже была, она заменяется на новую.

# Метод get_average() — возвращает среднее арифметическое температуры за все
# дни, для которых были добавлены данные.
# Если температура ни разу не добавлялась, метод должен вернуть 0.

# Метод get_max_day() — возвращает название дня недели, в который была
# зафиксирована самая высокая температура.
# Если температуры ещё не было ни в одном дне, метод должен вернуть None.


class WeatherLog:
    def __init__(self):
        self.temperatures = {}

    def add_temperature(self, day, temp):
        self.temperatures[day] = temp

    def get_average(self):
        if not self.temperatures:
            return 0
        return sum(self.temperatures.values()) / len(self.temperatures)

    def get_max_day(self):
        if not self.temperatures:
            return None
        return max(self.temperatures, key=self.temperatures.get)
