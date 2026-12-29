"""Pruebas de la práctica 9. Ejecutar python pruebas.py."""
from itertools import product, combinations
from fractions import Fraction
import unittest
import flujo as f


def partes(n):
    return [{i for i in range(n) if m >> i & 1} for m in range(1 << n)]


class Pruebas(unittest.TestCase):
    def test_01(self):
        for x in (1, 2, Fraction(1, 3)):
            r = f.Red()
            for i in (1, 2):
                r.arco(0, i, x)
                r.arco(i, 3, x)
            self.assertEqual(r.aumentar(0, 3), 2*x)

    def test_02(self):
        arcos = [(0, 1), (0, 2), (1, 2), (2, 1), (1, 3), (2, 3)]
        for cap in product(range(3), repeat=6):
            r = f.Red()
            for (u, v), x in zip(arcos, cap):
                r.arco(u, v, x)
            valor = r.aumentar(0, 3)
            def costo(s):
                return sum(x for (u, v), x in zip(arcos, cap) if u in s and v not in s)
            self.assertEqual(valor, min(costo(s) for s in partes(4) if 0 in s and 3 not in s))
            self.assertEqual(valor, costo(r.corte(0)))

    def test_03(self):
        self.assertEqual(f.disjuntos([(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)], 0, 4), 1)

    def test_04(self):
        e = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6)]
        self.assertEqual(f.popular(7, e, 0, 6), (2, {3}))

    def test_05(self):
        self.assertCountEqual(f.matching(2, 2, [(0, 0), (0, 1), (1, 0)]), [(0, 1), (1, 0)])

    def test_06(self):
        self.assertIsNone(f.casamiento([3], [3, 3], [[1, 1]]))
        self.assertEqual(f.casamiento([3], [3, 3], [[2, 1]]), {(0, 0): 2, (0, 1): 1})

    def test_07(self):
        self.assertIsNone(f.matriz([1], [2]))
        a = f.matriz([3, 2], [1, 2, 2])
        self.assertEqual(list(map(sum, a)), [3, 2])
        self.assertEqual(list(map(sum, zip(*a))), [1, 2, 2])

    def test_08(self):
        self.assertIsNone(f.hospital([[1, 2]], [{1, 2}], 2))
        self.assertEqual(f.hospital([[1, 2], [3]], [{1, 2, 3}, {2}], 2), {1: 0, 2: 1, 3: 0})

    def test_09(self):
        pares = [(i, j) for i in range(3) for j in range(3) if i != j]
        def grados(e):
            return tuple((sum(v == i for _, v in e), sum(u == i for u, _ in e)) for i in range(3))
        posibles = {grados([pares[i] for i in s]) for s in partes(6)}
        for d in product(list(product(range(3), repeat=2)), repeat=3):
            e = f.realizar(d)
            self.assertEqual(e is not None, d in posibles)
            if e is not None:
                self.assertEqual(grados(e), d)
                self.assertTrue(all(u != v for u, v in e))

    def test_10(self):
        self.assertEqual(f.eulerizar(3, [(0, 2)], [(0, 1), (1, 2)]), [(2, 0)])
        self.assertIsNone(f.eulerizar(3, [(0, 1), (1, 2)], []))

    def test_11(self):
        self.assertIsNone(f.zorros([2, 3]))
        a = [2, 3, 4, 9]
        mesas = f.zorros(a)
        self.assertCountEqual(sum(mesas, []), range(4))
        for m in mesas:
            self.assertGreaterEqual(len(m), 3)
            self.assertTrue(all(a[i]+a[j] in (5, 7, 11, 13) for i, j in zip(m, m[1:]+m[:1])))

    def test_12(self):
        self.assertEqual(f.operaciones([12, 18, 5], [(0, 1), (1, 2)]), 2)
        self.assertEqual(f.operaciones([8, 8, 8], [(0, 1), (2, 1)]), 3)

    def test_13(self):
        self.assertEqual(f.maquinas([7], [5, 4], [(0, 0), (0, 1)]), (2, {0}, {0, 1}))

    def test_14(self):
        e = [(0, 1), (1, 2), (2, 1)]
        for w in product(range(-2, 3), repeat=3):
            valor, elegidos = f.clausura(w, e)
            validos = [s for s in partes(3) if all(u not in s or v in s for u, v in e)]
            self.assertIn(elegidos, validos)
            self.assertEqual(valor, max(sum(w[i] for i in s) for s in validos))

    def test_15(self):
        for topes in product(range(4), repeat=3):
            normas = [(0, 2, 1, 5), (1, 2, 2, 7)]
            def valor(h):
                return sum(x*x for x in h)-sum(c for l, r, b, c in normas if max(h[l:r+1]) > b)
            v, h = f.edificios(topes, normas)
            self.assertEqual(v, valor(h))
            self.assertEqual(v, max(map(valor, product(*(range(t+1) for t in topes)))))

    def test_16(self):
        for a in product(range(1, 5), repeat=4):
            p = [3, 1, 5, 2]
            v, mazo = f.cartas(p, a)
            validos = [s for s in partes(4) if all(a[i]+a[j] not in (2, 3, 5, 7)
                                                   for i, j in combinations(s, 2))]
            self.assertIn(mazo, validos)
            self.assertEqual(v, max(sum(p[i] for i in s) for s in validos))
        self.assertEqual(f.nivel([3, 8], [1, 1], [2, 7], 3), 2)

    def test_17(self):
        asientos = list(product(range(2), range(3)))
        for s in partes(6):
            elegidos = f.examen({asientos[i] for i in s})
            self.assertEqual(len(elegidos), max(len(t) for t in partes(6) if t <= s and
                all(abs(i%3-j%3) != 1 for i, j in combinations(t, 2))))

    def test_18(self):
        e = [(0, 1), (0, 2), (1, 2)]
        v, a, b = f.destruir([4, 6, 1], [1, 2, 3], e)
        self.assertTrue(all(i in a or j in b for i, j in e))
        self.assertEqual(v, 5)

    def test_19(self):
        for datos in product((-2, 0, 3), repeat=6):
            a = [datos[:3], datos[3:]]
            v, filas, cols = f.grilla(a)
            def valor(r, c):
                if any(a[i][j] < 0 for i in r for j in c):
                    return -float('inf')
                return sum(a[i][j] for i in range(2) for j in range(3) if i in r or j in c)
            self.assertEqual(v, valor(filas, cols))
            self.assertEqual(v, max(valor(r, c) for r in partes(2) for c in partes(3)))


if __name__ == "__main__":
    unittest.main()
