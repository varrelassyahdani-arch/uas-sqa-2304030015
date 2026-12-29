import unittest
from kalkulator import hitung

class TestKalkulator(unittest.TestCase):

    def test_penjumlahan(self):
        self.assertEqual(hitung(5, "+", 3), 8)

    def test_pengurangan(self):
        self.assertEqual(hitung(5, "-", 3), 2)

    def test_perkalian(self):
        self.assertEqual(hitung(5, "*", 3), 15)

    def test_pembagian(self):
        self.assertEqual(hitung(6, "/", 3), 2)

    def test_modulo(self):
        self.assertEqual(hitung(5, "%", 2), 1)

if __name__ == "__main__":
    unittest.main()
