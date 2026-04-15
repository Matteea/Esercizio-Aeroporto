from it.google.persona.Capitano import Capitano
from it.google.persona.Crew import Crew
from it.google.persona.Passeggero import Passeggero


class Aereo:
    def __init__(self, capacity : int, flight_hours : int, flight_code : str):
        self.__capacity = capacity
        self.__flight_hours = flight_hours
        self.__flight_code = flight_code
        self.__people = []

    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity : int):
        self.__capacity = capacity

    def get_flight_hours(self):
        return self.__flight_hours

    def set_flight_hours(self, flight_hours : int):
        self.__flight_hours = flight_hours

    def get_flight_code(self):
        return self.__flight_code

    def set_flight_code(self, flight_code : str):
        self.__flight_code = flight_code

    def add_captain(self, captain : Capitano) -> bool:
        if len(self.__people) == 0 and self.__flight_hours <= captain.get_flight_hours():
            self.__people.append(captain)
            return True
        for person in self.__people:
            if isinstance(person, Capitano):
                return False
        if self.__flight_hours <= captain.get_flight_hours():
            self.__people.append(captain)
            return True
        return False

    def remove_captain(self, captain : Capitano) -> bool:
        if captain in self.__people:
            self.__people.remove(captain)
            return True
        return False

    def get_number_captain(self) -> int:
        number_of_captain = 0
        for person in self.__people:
            if isinstance(person, Capitano):
                number_of_captain += 1
        return number_of_captain

    def get_number_crew(self) -> int:
        number_of_crew = 0
        for person in self.__people:
            if isinstance(person, Crew):
                number_of_crew += 1
        return number_of_crew

    def get_number_passenger(self) -> int:
        number_of_passenger = 0
        for person in self.__people:
            if isinstance(person, Passeggero):
                number_of_passenger += 1
        return number_of_passenger

    def add_passenger(self, passenger : Passeggero) -> bool:
        if self.get_number_passenger() < self.__capacity and passenger.get_flight_pass().get_flight_code() == self.__flight_code:
            self.__people.append(passenger)
            return True
        return False

    def add_crew(self, crew : Crew) -> bool:
        self.__people.append(crew)
        return True

    def info_people(self):
        if len(self.__people) == 0:
            return "Non è presente nessuno"
        captain = []
        crews = []
        passengers = []
        for person in self.__people:
            if isinstance(person, Capitano):
                captain.append(person)
            if isinstance(person, Crew):
                crews.append(person)
            if isinstance(person, Passeggero):
                passengers.append(person)
        separator = "\n##################################\n"
        output = "CAPITANO\n"
        for person in captain:
            output += "\n" + str(person)
        output += "\n" + separator + "\nCREW\n"
        for person in crews:
            output += "\n" + str(person)
        output += "\n" + separator + "\nPASSEGGERI\n"
        for person in passengers:
            output += "\n" + str(person)

        return output


