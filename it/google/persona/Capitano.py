from it.google.persona.Persona import Persona

class Capitano(Persona):
    def __init__(self, name : str, age : int, flight_hours : int):
        super().__init__(name, age)
        self.__flight_hours = flight_hours

    def get_flight_hours(self):
        return self.__flight_hours

    def set_flight_hours(self, flight_hours : int):
        self.__flight_hours = flight_hours

    def __str__(self):
        return f"{super().__str__()}, {self.__flight_hours}"