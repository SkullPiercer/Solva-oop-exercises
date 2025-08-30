# Создайте класс User, который при инициализации принимает имя и возраст.
# Добавьте метод greet(), который возвращает строку:
# "Привет, меня зовут <имя> и мне <возраст> лет."
# Имя всегда должно быть с большой буквы!


class User:
    def __init__(self, name, age):
        self.name = name.capitalize()
        self.age = age

    def greet(self):
        return f"Привет, меня зовут {self.name} и мне {self.age} лет."
