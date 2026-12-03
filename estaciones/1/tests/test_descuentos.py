import unittest

from descuentos import aplicar_descuento


class PruebasDescuento(unittest.TestCase):
    def test_vip(self):
        self.assertEqual(aplicar_descuento(100, "VIP"), 80.0)

    def test_estudiante(self):
        self.assertEqual(aplicar_descuento(100, "ESTUDIANTE"), 90.0)

    def test_general_sin_descuento(self):
        self.assertEqual(aplicar_descuento(100, "GENERAL"), 100.0)


if __name__ == "__main__":
    unittest.main()
