"""Ejemplos, casos límite y comparaciones en grafos chicos."""
from itertools import product
from math import inf
from pathlib import Path
from runpy import run_path
import unittest
import caminos as c

fantasma = run_path(str(Path(__file__).with_name("01-fantasmagorico.py")))["fantasmagorico"]


class Pruebas(unittest.TestCase):
    def test_01(self):
        g = {-1: [0], 0: [-1, 1], 1: [0], 2: []}
        self.assertEqual(fantasma(g, {-1, 0}, {1}), (0, 1))
        self.assertIsNone(fantasma(g, {0}, {2}))
        self.assertIsNone(fantasma(g, {0}, set()))

    def test_02(self):
        self.assertEqual(c.grilla([[1, 3, 6], [6, 7, 4], [4, 9, 3]], 10, (0, 0), 0), 2)
        self.assertEqual(c.grilla([[1, 1]], 4, (0, 0), 0), 3)
        self.assertIsNone(c.grilla([[1]], 4, (0, 0), 0))

    def test_03(self):
        e = [(0, 1, 3), (0, 2, 4), (1, 2, -2)]
        d, p = c.dag(4, e, 0)
        self.assertEqual(d, [0, 3, 1, inf])
        self.assertEqual(c._ruta(p, 0, 2), [0, 1, 2])
        self.assertEqual(c.dag(4, e, 0, True)[0], [0, 3, 4, -inf])

    def test_04(self):
        e = [(0, 1, 2), (1, 0, 1)]
        self.assertTrue(c.peaje([-5, 1], e))
        self.assertFalse(c.peaje([-4, 1], e))
        self.assertTrue(c.peaje([5, 1], e, {0}))
        self.assertFalse(c.peaje([5, 5], e, {0, 1}))

    def test_05(self):
        e = [(0, 1, 1), (1, 3, 1), (0, 2, 1), (2, 3, 1)]
        self.assertIsNone(c.sin_eficientes(4, e, 0, 3))
        self.assertEqual(c.sin_eficientes(4, e+[(0, 3, 5)], 0, 3), (5, [0, 3]))

    def test_06(self):
        e = [(0, 1, 1), (1, 0, 7), (0, 2, 2)]
        self.assertEqual(c.acotado(3, e, 0, 2, 10), 1)
        self.assertIsNone(c.acotado(3, e, 0, 2, 1))

    def test_07(self):
        e = [(0, 1, 1), (1, 0, -4), (0, 2, 2)]
        self.assertEqual(c.cuasi(3, e, 0, 2), (-1, [0, 1, 0, 2]))
        self.assertIsNone(c.cuasi(3, [(0, 1, -1), (1, 2, -1)], 0, 2))

    def test_08(self):
        for pesos in product(range(3), repeat=6):
            e = [(u, v, w) for (u, v), w in zip(
                [(0, 1), (1, 2), (2, 3), (0, 2), (1, 3), (2, 1)], pesos) if w]
            def distancia(arcos):
                return c._floyd(4, arcos, True)[0][3]
            base = distancia(e)
            self.assertCountEqual(c.criticas(4, e, 0, 3),
                                  [i for i in range(len(e)) if distancia(e[:i]+e[i+1:]) > base])

    def test_09(self):
        e = [(0, 1, 0), (1, 2, -1), (2, 1, 1), (1, 3, 1)]
        self.assertGreater(c.eficiencia(4, e)[1], c.eficiencia(4, e, True)[1])
        self.assertEqual(c.eficiencia(4, e[:2]), c.eficiencia(4, e[:2], True))
        self.assertIsNone(c.mas_eficiente(2, []))
        self.assertEqual(c.mas_eficiente(4, [(0, 1, 2), (1, 2, -1), (2, 3, 2)]), 1)
        self.assertEqual(c.eficiencia(4, e, True), [3, 2, 2, 3])

    def test_10(self):
        e = [(0, 1, 1), (1, 1, 2), (0, 2, -5)]
        self.assertEqual(c.puntajes(3, e), -5)
        self.assertIsNone(c.testigo_puntajes(3, e))
        self.assertEqual(c.testigo_puntajes(3, e+[(1, 2, -20)]), ([0], [1], [3]))
        self.assertEqual(c.puntajes(3, e+[(1, 2, -20)]), inf)
        self.assertIsNone(c.puntajes(3, e[:2]))

    def test_11(self):
        e = [(0, 1, 1), (1, 2, 5), (2, 3, 1), (0, 2, 9)]
        self.assertEqual(c.depositos(4, e, [0], 1), ([0, 1, 6, 7], [3], (1, 3), 3))

    def test_12(self):
        self.assertEqual(c.comidas([0, 1, 2], [(0, 1, 1), (0, 2, 2)], 2), 4)
        self.assertIsNone(c.comidas([0, 1], [(0, 1, 1)], 2))

    def test_13(self):
        e = [(0, 1, -1), (1, 2, 2), (2, 3, -1), (3, 2, 0), (1, 4, 2)]
        self.assertEqual(c.mixto(2, e, 0, 4), (1, [0, 1, 4]))
        self.assertEqual(c.mixto(2, e, 0, 3), (-inf, None))
        self.assertEqual(c.mixto(2, e, 2, 0), (inf, None))

    def test_14(self):
        e = [(0, 1, 1), (1, 2, 1), (0, 2, 2)]
        self.assertTrue(c.geodesico(3, e, {0, 2}))
        self.assertFalse(c.geodesico(3, e, {0, 1}))

    def test_15(self):
        r = [[], [0], [0], [0, 1, 2]]
        self.assertEqual(c.proyecto([0, 4, 4, 0], r), [0, 1, 2, 3])
        self.assertEqual(c.proyecto([0, 4, 3, 0], r), [0, 1, 3])

    def test_16(self):
        self.assertEqual(c.par([[1, 3], [2], [0], []], 0, 3), [0, 1, 2, 0, 3])
        self.assertIsNone(c.par([[1], []], 0, 1))

    def test_17(self):
        e = [(0, 1, 2), (1, 3, 2), (0, 2, 1)]
        self.assertEqual(c.superadoras(4, e, 0, 3, [(0, 3, 4), (2, 3, 2)]), [1])

    def test_18(self):
        self.assertEqual(c.multiplicativo(3, [(0, 1, 2), (1, 2, 3), (0, 2, 7)], 0, 2), [0, 1, 2])

    def test_18_productos_cercanos(self):
        a = 10**18
        e = [(0, 2, 2*a+1), (0, 1, a), (1, 2, 2)]
        self.assertEqual(c.multiplicativo(3, e, 0, 2), [0, 1, 2])
        self.assertEqual(c.multiplicativo(3, e, 1, 1), [1])
        self.assertIsNone(c.multiplicativo(3, e, 2, 0))

    def test_19(self):
        self.assertIsNone(c.multiplo(3, 1))
        for d in range(1, 20):
            ejemplos = {}
            for x in range(d, 5000, d):
                ejemplos.setdefault(sum(map(int, str(x))), str(x))
            for s, esperado in ejemplos.items():
                self.assertEqual(c.multiplo(d, s), esperado)

    def test_20(self):
        self.assertEqual(c.vuelto([1, 5, 12], 15), [5]*3)
        self.assertEqual(c.vuelto([2], 0), [])
        self.assertIsNone(c.vuelto([2], 3))


if __name__ == "__main__":
    unittest.main()
