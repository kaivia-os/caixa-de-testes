import unittest

from caixa.calc import media, soma, total_pedido


class TestCalc(unittest.TestCase):
    def test_soma(self):
        self.assertEqual(soma(2, 3), 5)

    def test_media(self):
        self.assertEqual(media([1, 2, 3, 4]), 2.5)

    def test_media_vazia(self):
        with self.assertRaises(ValueError):
            media([])

    def test_total_pedido(self):
        itens = [("caneta", 3, 1.5), ("caderno", 2, 10.0)]
        self.assertEqual(total_pedido(itens), 24.5)

    def test_total_pedido_negativo(self):
        with self.assertRaises(ValueError):
            total_pedido([("x", -1, 1.0)])


if __name__ == "__main__":
    unittest.main()
