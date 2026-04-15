import unittest

from it.google.persona.CartaDimbarco import CartaDimbarco


class MyTestCase(unittest.TestCase):

    def test_get(self):
        carta = CartaDimbarco("2332423")
        self.assertEqual(carta.get_flight_code(), "2332423")

    def test_set_flight_code(self):
        carta = CartaDimbarco("31821823829")
        carta.set_flight_code("322342424")
        self.assertEqual(carta.get_flight_code(), "322342424")

    def test_output(self):
        carta = CartaDimbarco("34234234234")
        self.assertEqual(str(carta), "34234234234")


if __name__ == '__main__':
    unittest.main()
