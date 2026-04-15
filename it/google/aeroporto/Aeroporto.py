import random

from it.google.aereo.Aereo import Aereo


class Aeroporto:
    def __init__(self, capacity : int, name: str):
        self.__capacity = capacity
        self.__name = name
        self.__planes = []

    def get_capacity(self):
        return self.__capacity

    def set_capacity(self, capacity: int):
        self.__capacity = capacity

    def get_name(self):
        return self.__name

    def set_name(self, name : str):
        self.__name = name

    def get_number_planes(self):
        return len(self.__planes)

    def add_plane(self, plane : Aereo):
        if len(self.__planes) < self.__capacity:
            self.__planes.append(plane)

    def remove_random_plane(self):
        if len(self.__planes) == 0:
            return None
        number = random.randint(0, len(self.__planes) - 1)
        return self.__planes.pop(number)

    def remove_plane(self, plane : Aereo):
        if plane in self.__planes:
            self.__planes.remove(plane)
            return plane
        return None

    def __str__(self):
        if len(self.__planes) == 0:
            return f"{self.__name}, {self.__capacity}"
        codici = []
        for plane in self.__planes:
            codici.append(plane.get_flight_code())
        stringa_codici = ", ".join(codici)
        return f"{self.__name}, {self.__capacity}\nCodici voli: {stringa_codici}"