import unittest
from telecom_billing import calcular_factura

class TestTelecomBilling(unittest.TestCase):
    
    def test_manana_regular_semana(self):
        resultado = calcular_factura(10, "Regular", 9, "Lunes")
        self.assertEqual(resultado, 150.0)
        
    def test_manana_corporativo_semana(self):
        resultado = calcular_factura(10, "Corporativo", 10, "Martes")
        self.assertEqual(resultado, 120.0)

    def test_tarde_regular_semana(self):
        resultado = calcular_factura(10, "Regular", 15, "Miercoles")
        self.assertEqual(resultado, 120.0)
        
    def test_tarde_corporativo_semana(self):
        resultado = calcular_factura(10, "Corporativo", 16, "Jueves")
        self.assertEqual(resultado, 96.0)

if __name__ == '__main__':
    unittest.main()
