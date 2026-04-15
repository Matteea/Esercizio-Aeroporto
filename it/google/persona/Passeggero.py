from it.google.persona.CartaDimbarco import CartaDimbarco
from it.google.persona.Persona import Persona

class Passeggero(Persona):
    def __init__(self, name : str, age : int, flight_pass : CartaDimbarco):
        super().__init__(name, age)
        self.__flight_pass = flight_pass

    def get_flight_pass(self):
        return self.__flight_pass

    def set_flight_pass(self, flight_pass : CartaDimbarco):
        self.__flight_pass = flight_pass

    def __str__(self):
        return f"{super().__str__()}, {self.__flight_pass}"