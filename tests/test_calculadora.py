import unittest

from src.calculadora import (
    soma,
    subtracao,
    multiplicacao,
    divisao,
    potencia,
    porcentagem,
    raiz_quadrada,
    media,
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

    def test_raiz_quadrada(self):
        self.assertEqual(raiz_quadrada(9), 3)

    def test_raiz_negativa(self):
        with self.assertRaises(ValueError):
            raiz_quadrada(-1)

    def test_media(self):
        self.assertEqual(media([6, 8, 10]), 8)

    def test_media_vazia(self):
        with self.assertRaises(ValueError):
            media([])


if __name__ == "__main__":
    unittest.main()
