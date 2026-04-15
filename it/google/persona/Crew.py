from it.google.persona.Persona import Persona

class Crew(Persona):
    def __init__(self, name : str, age : int, job : str):
        super().__init__(name, age)
        self.__job = job

    def get_job(self):
        return self.__job

    def set_job(self, job : str):
        self.__job = job

    def __str__(self):
        return f"{super().__str__()}, {self.__job}"