import unittest

from it.google.aereo.Aereo import Aereo
from it.google.persona.CartaDimbarco import CartaDimbarco
from it.google.persona.Capitano import Capitano
from it.google.persona.Crew import Crew
from it.google.persona.Passeggero import Passeggero


class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.capitano1 = Capitano("Dario", 54, 213)
        self.capitano2 = Capitano("Lucia", 48, 178)
        self.capitano3 = Capitano("Luca", 30, 20)
        self.crew1 = Crew("Giovanni", 32, "Attendant")
        self.crew2 = Crew("Alessia", 21, "Hostess")
        self.crew3 = Crew("Marco", 31, "Director")
        self.crew4 = Crew("Giorgia", 42, "Engineer")
        self.carta1 = CartaDimbarco("12345")
        self.carta2 = CartaDimbarco("6789")
        self.passeggero1 = Passeggero("Steven", 21, self.carta1)
        self.passeggero2 = Passeggero("George", 21, self.carta1)
        self.passeggero3 = Passeggero("John", 21, self.carta2)
        self.passeggero4 = Passeggero("Alicia", 21, self.carta1)
        self.passeggero5 = Passeggero("Elizabeth", 21, self.carta1)
        self.passeggero6 = Passeggero("Carl", 21, self.carta1)
        self.passeggero7 = Passeggero("Cassie", 21, self.carta2)
        self.passeggero8 = Passeggero("Nadia", 21, self.carta1)
        self.passeggero9 = Passeggero("Fred", 21, self.carta1)
        self.passeggero10 = Passeggero("Thomas", 21, self.carta1)
        self.aereo = Aereo(5, 150,"12345")

    def test_get(self):
        self.assertEqual(self.aereo.get_capacity(), 5)
        self.assertEqual(self.aereo.get_flight_hours(), 150)
        self.assertEqual(self.aereo.get_flight_code(), "12345")

    def test_set(self):
        self.aereo.set_capacity(4)
        self.aereo.set_flight_hours(15)
        self.aereo.set_flight_code("123456")
        self.assertEqual(self.aereo.get_capacity(), 4)
        self.assertEqual(self.aereo.get_flight_hours(), 15)
        self.assertEqual(self.aereo.get_flight_code(), "123456")

    def test_add_captain(self):
        #Nessun capitano ma poche ore di volo
        result = self.aereo.add_captain(self.capitano3)
        self.assertFalse(result)
        self.assertEqual(self.aereo.get_number_captain(), 0)
        #Nessun capitano e ore di volo giuste
        result1 = self.aereo.add_captain(self.capitano2)
        self.assertTrue(result1)
        self.assertEqual(self.aereo.get_number_captain(), 1)
        #Già presente capitano
        result2 = self.aereo.add_captain(self.capitano1)
        self.assertFalse(result2)
        self.assertEqual(self.aereo.get_number_captain(), 1)

    def test_remove_captain(self):
        #Non è presente nessun capitano
        result = self.aereo.remove_captain(self.capitano1)
        self.assertFalse(result)
        self.assertEqual(self.aereo.get_number_captain(), 0)
        #Rimuovo il capitano sbagliato
        self.aereo.add_captain(self.capitano2)
        self.assertEqual(self.aereo.get_number_captain(), 1)
        result1 = self.aereo.remove_captain(self.capitano1)
        self.assertFalse(result1)
        self.assertEqual(self.aereo.get_number_captain(), 1)
        #Rimuovo il capitano giusto
        result2 = self.aereo.remove_captain(self.capitano2)
        self.assertTrue(result2)
        self.assertEqual(self.aereo.get_number_captain(), 0)

    def test_add_crew(self):
        result = self.aereo.add_crew(self.crew1)
        self.assertTrue(result)
        self.assertEqual(self.aereo.get_number_crew(), 1)
        self.aereo.add_crew(self.crew2)
        self.aereo.add_crew(self.crew3)
        self.assertEqual(self.aereo.get_number_crew(), 3)

    def test_add_passenger(self):
        #Capienza disponibile e carta d'imbarco giusta
        result = self.aereo.add_passenger(self.passeggero1)
        self.assertTrue(result)
        self.aereo.add_passenger(self.passeggero2)
        self.assertEqual(self.aereo.get_number_passenger(), 2)
        #Capienza disponibile ma carta d'imbarco sbagliata
        result1 = self.aereo.add_passenger(self.passeggero3)
        self.assertFalse(result1)
        self.assertEqual(self.aereo.get_number_passenger(), 2)
        #Capienza non disponibile (carta d'imbarco sia giusta che sbagliata)
        self.aereo.add_passenger(self.passeggero4)
        self.aereo.add_passenger(self.passeggero5)
        self.aereo.add_passenger(self.passeggero6)
        self.assertEqual(self.aereo.get_number_passenger(), 5)
        result2 = self.aereo.add_passenger(self.passeggero8)
        self.assertFalse(result2)
        self.assertEqual(self.aereo.get_number_passenger(), 5)
        result3 = self.aereo.add_passenger(self.passeggero9)
        self.assertFalse(result3)
        self.assertEqual(self.aereo.get_number_passenger(), 5)

    def test_output(self):
        #Nessuno presente
        vuoto = self.aereo.info_people()
        self.assertEqual(vuoto, "Non è presente nessuno")
        #Inserimento
        self.aereo.add_captain(self.capitano2)
        self.aereo.add_crew(self.crew1)
        self.aereo.add_crew(self.crew2)
        self.aereo.add_passenger(self.passeggero4)
        self.aereo.add_passenger(self.passeggero5)
        self.aereo.add_passenger(self.passeggero6)
        result = self.aereo.info_people()
        #Se ci sono queste stringhe detro l'output'
        self.assertIn("CAPITANO", result)
        self.assertIn("CREW", result)
        self.assertIn("PASSEGGERO", result)
        self.assertIn(str(self.capitano2), result)
        self.assertIn(str(self.crew1), result)
        self.assertIn(str(self.crew2), result)
        self.assertIn(str(self.passeggero4), result)
        self.assertIn(str(self.passeggero5), result)
        self.assertIn(str(self.passeggero6), result)



if __name__ == '__main__':
    unittest.main()
