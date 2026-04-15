import unittest

from it.google.aereo.Aereo import Aereo
from it.google.aeroporto.Aeroporto import Aeroporto


class MyTestCase(unittest.TestCase):
    def setUp(self):
        self.aereo1 = Aereo(5, 150, "328294")
        self.aereo2 = Aereo(3, 150, "94234924")
        self.aereo3 = Aereo(5, 150, "594353958")
        self.aereo4 = Aereo(5, 150, "9432483298")
        self.aeroporto = Aeroporto(2, "Linate")

    def test_get(self):
        self.assertEqual(self.aeroporto.get_capacity(), 2)
        self.assertEqual(self.aeroporto.get_name(), "Linate")

    def test_set(self):
        self.aeroporto.set_capacity(4)
        self.aeroporto.set_name("Malpensa")
        self.assertEqual(self.aeroporto.get_capacity(), 4)
        self.assertEqual(self.aeroporto.get_name(), "Malpensa")

    def test_add_plane(self):
        self.assertEqual(self.aeroporto.get_number_planes(), 0)
        #Capienza disponibile
        self.aeroporto.add_plane(self.aereo1)
        self.assertEqual(self.aeroporto.get_number_planes(), 1)
        self.aeroporto.add_plane(self.aereo2)
        self.assertEqual(self.aeroporto.get_number_planes(), 2)
        #Capienza non disponibile
        self.aeroporto.add_plane(self.aereo3)
        self.assertEqual(self.aeroporto.get_number_planes(), 2)

    def test_remove_plane(self):
        self.aeroporto.add_plane(self.aereo1)
        self.aeroporto.add_plane(self.aereo2)
        self.assertEqual(self.aeroporto.get_number_planes(), 2)
        #Rimozione dell'aereo1
        result = self.aeroporto.remove_plane(self.aereo1)
        self.assertIs(result, self.aereo1)
        self.assertEqual(self.aeroporto.get_number_planes(), 1)
        #Rimozione Aereo non presente
        result1 = self.aeroporto.remove_plane(self.aereo4)
        self.assertIsNone(result1)
        self.assertEqual(self.aeroporto.get_number_planes(), 1)

    def test_remove_random_plane(self):
        self.aeroporto.add_plane(self.aereo1)
        self.aeroporto.add_plane(self.aereo2)
        self.assertEqual(self.aeroporto.get_number_planes(), 2)
        #Rimosso un aereo casuale
        rimosso = self.aeroporto.remove_random_plane()
        self.assertEqual(self.aeroporto.get_number_planes(), 1)
        #controllo se l'aereo rimosso apparteneva a quelli presenti
        aerei = [self.aereo1, self.aereo2]
        self.assertIn(rimosso, aerei)
        aerei.remove(rimosso)
        #Rimosso un altro aereo
        rimosso1 = self.aeroporto.remove_random_plane()
        self.assertEqual(self.aeroporto.get_number_planes(), 0)
        self.assertIn(rimosso1, aerei)
        #Rimozione nulla se non ci sono aerei
        rimosso2 = self.aeroporto.remove_random_plane()
        self.assertEqual(self.aeroporto.get_number_planes(), 0)
        self.assertIsNone(rimosso2)

    def test_output(self):
        self.assertEqual(str(self.aeroporto), "Linate, 2")
        self.aeroporto.add_plane(self.aereo1)
        self.aeroporto.add_plane(self.aereo2)
        self.assertEqual(str(self.aeroporto), "Linate, 2\nCodici voli: 328294, 94234924")
        pass


if __name__ == '__main__':
    unittest.main()
