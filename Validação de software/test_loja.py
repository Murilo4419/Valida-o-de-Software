import unittest
from loja import calcular_total

class TestCalcularTotal(unittest.TestCase):

    def test_premium_com_desconto(self):
        self.assertEqual(calcular_total(250, "premium"), 225.00)

    def test_comum_com_desconto(self):
        self.assertEqual(calcular_total(300, "comum"), 285.00)

    # Testes pedidos
    def test_premium_exatamente_no_limite(self):
        self.assertEqual(calcular_total(200, "premium"), 180.00)

    def test_premium_abaixo_do_limite(self):
        self.assertEqual(calcular_total(199.99, "premium"), 199.99)

    def test_comum_abaixo_do_limite(self):
        self.assertEqual(calcular_total(299.99, "comum"), 299.99)

    def test_valor_zero_ou_negativo(self):
        with self.assertRaises(ValueError):
            calcular_total(0, "comum")
        with self.assertRaises(ValueError):
            calcular_total(-50, "premium")

    def test_tipo_cliente_invalido(self):
        with self.assertRaises(ValueError):
            calcular_total(100, "ouro")

if __name__ == "__main__":
    unittest.main()
