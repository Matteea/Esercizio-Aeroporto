import unittest

from it.google.persona.Crew import Crew


class MyTestCase(unittest.TestCase):
    def test_get(self):
        crew = Crew("Alice", 30, "Hostess")
        self.assertEqual(crew.get_name(), "Alice")
        self.assertEqual(crew.get_age(), 30)
        self.assertEqual(crew.get_job(), "Hostess")

    def test_set_name(self):
        crew = Crew("Bob", 25, "Attendant")
        crew.set_name("Roberto")
        self.assertEqual(crew.get_name(), "Roberto")

    def test_set_age(self):
        crew = Crew("Carla", 40, "Engineer")
        crew.set_age(41)
        self.assertEqual(crew.get_age(), 41)

    def test_set_job(self):
        crew = Crew("Carla", 40, "Engineer")
        crew.set_job("Director")
        self.assertEqual(crew.get_job(), "Director")

    def test_output(self):
        crew = Crew("Dario", 22, "Hostess")
        self.assertEqual(str(crew), "Dario, 22, Hostess")


if __name__ == '__main__':
    unittest.main()
