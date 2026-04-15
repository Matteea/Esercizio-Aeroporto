import unittest

from it.google.persona.CartaDimbarco import CartaDimbarco
from it.google.persona.Passeggero import Passeggero


class MyTestCase(unittest.TestCase):

    def setUp(self):
        self.carta = CartaDimbarco("4329329052")
        self.carta1 = CartaDimbarco("12343002")

    def test_get(self):
        passeggero = Passeggero("Alice", 30, self.carta)
        self.assertEqual(passeggero.get_name(), "Alice")
        self.assertEqual(passeggero.get_age(), 30)
        self.assertEqual(passeggero.get_flight_pass(), self.carta)

    def test_set_name(self):
        passeggero = Passeggero("Bob", 25, self.carta)
        passeggero.set_name("Roberto")
        self.assertEqual(passeggero.get_name(), "Roberto")

    def test_set_age(self):
        passeggero = Passeggero("Carla", 40, self.carta)
        passeggero.set_age(41)
        self.assertEqual(passeggero.get_age(), 41)

    def test_set_flight_pass(self):
        passeggero = Passeggero("Alice", 30, self.carta)
        passeggero.set_flight_pass(self.carta1)
        self.assertEqual(passeggero.get_flight_pass(), self.carta1)

    def test_output(self):
        passeggero = Passeggero("Dario", 22, self.carta)
        self.assertEqual(str(passeggero), "Dario, 22, 4329329052")


if __name__ == '__main__':
    unittest.main()
