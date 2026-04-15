class Persona:
    def __init__(self, name : str, age : int):
        self.__name = name
        self.__age = age

    def get_name(self):
        return self.__name

    def set_name(self, name : str):
        self.__name = name

    def get_age(self):
        return self.__age

    def set_age(self, age : int):
        self.__age = age

    def __str__(self):
        return f"{self.__name}, {self.__age}"
