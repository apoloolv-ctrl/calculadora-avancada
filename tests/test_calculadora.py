import unittest

from src.calculadora import (
    soma,
    subtracao,
    multiplicacao,
    divisao,
    potencia,
    porcentagem,
)


class TestCalculadora(unittest.TestCase):

    def test_soma(self):
        self.assertEqual(soma(5, 3), 8)

    def test_subtracao(self):
        self.assertEqual(subtracao(10, 4), 6)

    def test_multiplicacao(self):
        self.assertEqual(multiplicacao(3, 4), 12)

    def test_divisao(self):
        self.assertEqual(divisao(10, 2), 5)

    def test_divisao_por_zero(self):
        with self.assertRaises(ValueError):
            divisao(10, 0)

    def test_potencia(self):
        self.assertEqual(potencia(2, 3), 8)

    def test_porcentagem(self):
        self.assertEqual(porcentagem(200, 10), 20)

    def test_soma_negativa(self):
        self.assertEqual(soma(-5, -3), -8)


if __name__ == "__main__":
    unittest.main()
