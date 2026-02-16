import unittest
from math_utils import es_multiplo_de

class TestEsMultiploDe(unittest.TestCase):
    def test_4_es_multiplo_de_2(self):
        self.assertTrue(es_multiplo_de(4, 2))
    
    def test_8_es_multiplo_de_3(self):
        # 8 no es múltiplo de 3
        self.assertFalse(es_multiplo_de(8, 3))

    def test_10_es_multiplo_de_0(self):
        # Ningún número es múltiplo de 0 (división por 0)
        self.assertFalse(es_multiplo_de(10, 0))

    def test_negativos(self):
        # Los negativos se deben comportar como los positivos
        self.assertTrue(es_multiplo_de(-9, -3))

if __name__ == "__main__":
    unittest.main()