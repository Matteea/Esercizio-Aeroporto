import unittest

from it.google.persona.Capitano import Capitano


class MyTestCase(unittest.TestCase):

    def test_get(self):
        capitano = Capitano("Alice", 30, 128)
        self.assertEqual(capitano.get_name(), "Alice")
        self.assertEqual(capitano.get_age(), 30)
        self.assertEqual(capitano.get_flight_hours(), 128)

    def test_set_name(self):
        capitano = Capitano("Bob", 25, 64)
        capitano.set_name("Roberto")
        self.assertEqual(capitano.get_name(), "Roberto")

    def test_set_age(self):
        capitano = Capitano("Carla", 40, 43)
        capitano.set_age(41)
        self.assertEqual(capitano.get_age(), 41)

    def test_set_flight_hours(self):
        capitano = Capitano("Alice", 30, 64)
        capitano.set_flight_hours(30)
        self.assertEqual(capitano.get_flight_hours(), 30)

    def test_output(self):
        capitano = Capitano("Dario", 22, 234)
        self.assertEqual(str(capitano), "Dario, 22, 234")


if __name__ == '__main__':
    unittest.main()
