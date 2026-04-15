class CartaDimbarco:
    def __init__(self, flight_code : str):
        self.__flight_code = flight_code

    def get_flight_code(self):
        return self.__flight_code

    def set_flight_code(self, flight_code : str):
        self.__flight_code = flight_code

    def __str__(self):
        return f"{self.__flight_code}"