import unittest

from it.google.persona.Persona import Persona


class MyTestCase(unittest.TestCase):

    def test_get(self):
        persona = Persona("Alice", 30)
        self.assertEqual(persona.get_name(), "Alice")
        self.assertEqual(persona.get_age(), 30)

    def test_set_name(self):
        persona = Persona("Bob", 25)
        persona.set_name("Roberto")
        self.assertEqual(persona.get_name(), "Roberto")

    def test_set_age(self):
        persona = Persona("Carla", 40)
        persona.set_age(41)
        self.assertEqual(persona.get_age(), 41)

    def test_output(self):
        persona = Persona("Dario", 22)
        self.assertEqual(str(persona), "Dario, 22")


if __name__ == '__main__':
    unittest.main()
