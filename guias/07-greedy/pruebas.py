"""Comparaciones con enumeración exhaustiva en instancias chicas."""
from functools import lru_cache
from itertools import combinations, permutations, product, accumulate
import unittest
import golosos as g


def grafo(n, aristas):
    adj = [[] for _ in range(n)]
    for u, v in aristas:
        adj[u].append(v)
        adj[v].append(u)
    return adj


@lru_cache(None)
def minimo_sumas(a):
    if len(a) < 2:
        return 0
    return min(a[i]+a[j] + minimo_sumas(tuple(sorted(
        [x for k, x in enumerate(a) if k not in (i, j)] + [a[i]+a[j]])))
        for i, j in combinations(range(len(a)), 2))


class Pruebas(unittest.TestCase):
    def test_caramelos(self):
        for c in product(range(-1, 3), repeat=4):
            for k in range(5):
                for metodo in ("directo", "orden", "heap"):
                    valor, ids = g.caramelos(c, k, metodo)
                    self.assertEqual(len(set(ids)), k)
                    self.assertEqual(valor, sum(c[i] for i in ids))
                    self.assertEqual(valor, max(map(sum, combinations(c, k))))

    def test_ruta(self):
        self.assertEqual(g.ruta([0], 0, 0), (0, []))
        for mask in product((0, 1), repeat=6):
            x = [0]+[i+1 for i, b in enumerate(mask) if b]
            for c in range(8):
                mejor = next((k for k in range(1, len(x)+1)
                              for t in combinations(x[1:], k-1)
                              if all(v-u <= c for u, v in zip((0,)+t, t+(7,)))), None)
                r = g.ruta([0]+x, c, 7)
                self.assertEqual(r and r[0], mejor)
                if r:
                    k, p = r
                    self.assertEqual((len(p), p[0]), (k, 0))
                    self.assertTrue(set(p) <= set(x))
                    self.assertTrue(all(0 < v-u <= c for u, v in zip(p, p[1:]+[7])))

    def test_subconjunto(self):
        self.assertIsNone(g.subconjunto_goloso([3, 4, 5], 7))
        self.assertEqual(g.subconjunto_goloso([1, 2, 4, 6, 7], 10), [7, 2, 1])
        self.assertEqual(4+6, 10)

    def test_cubrimiento(self):
        e = [(0, i) for i in range(1, 4)]+[(i, i+3) for i in range(1, 4)]
        r = g.cubrimiento(grafo(7, e))
        self.assertEqual(r, [0, 1, 2, 3])
        self.assertEqual(next(k for k in range(8) for s in combinations(range(7), k)
                              if all(i in s or j in s for i, j in e)), 3)

    def test_deadlines(self):
        for d in product(range(5), repeat=4):
            p = g.deadlines(d)
            self.assertTrue(all(i+1 <= d[j] for i, j in enumerate(p)))
            self.assertEqual(len(set(p)), max(sum(i+1 <= x for i, x in enumerate(t))
                                               for t in permutations(d)))

    def test_producto(self):
        for v, w in product(list(product(range(-1, 2), repeat=3)), repeat=2):
            a, b = g.producto(v, w)
            self.assertEqual(sum(v[i]*w[j] for i, j in zip(a, b)),
                             min(sum(x*y for x, y in zip(v, t)) for t in permutations(w)))

    def test_demoras(self):
        for t in product(range(1, 4), repeat=4):
            valor, p = g.demoras(t)
            self.assertEqual(valor, sum(accumulate(t[i] for i in p)))
            self.assertEqual(valor, min(sum(accumulate(x)) for x in permutations(t)))

    def test_mex(self):
        def puntaje(b):
            return sum(next(j for j in range(i+1) if j not in b[:i])
                       for i in range(1, len(b)+1))
        for a in product((0, 1, 2, 3, 100), repeat=4):
            v, b = g.max_mex(a)
            self.assertCountEqual(a, b)
            self.assertEqual(v, puntaje(b))
            self.assertEqual(v, max(map(puntaje, permutations(a))))

    def test_coloreo(self):
        camino = grafo(4, [(0, 1), (1, 2), (2, 3)])
        self.assertEqual(g.coloreo(camino, [0, 3, 1, 2]), [0, 1, 2, 0])
        adj = grafo(5, product(range(2), range(2, 5)))
        for p in permutations(range(5)):
            c = g.coloreo(adj, p)
            self.assertEqual(set(c), {0, 1})
            self.assertTrue(all(c[i] != c[j] for i in range(2) for j in range(2, 5)))

    def test_caballeros(self):
        for a in product(list(product(range(3), repeat=2)), repeat=4):
            n, s = g.caballeros(a)
            self.assertCountEqual(n+s, range(4))
            self.assertEqual(len(n), 2)
            def costo(t):
                return sum(x if i in t else y for i, (x, y) in enumerate(a))
            self.assertEqual(costo(n), min(map(costo, combinations(range(4), 2))))

    def test_division(self):
        pares = list(combinations(range(5), 2))
        for mask in product((0, 1), repeat=len(pares)):
            e = [p for p, b in zip(pares, mask) if b]
            a, b = g.division(grafo(5, e))
            self.assertCountEqual(a+b, range(5))
            self.assertLessEqual(2*sum((i in a) == (j in a) for i, j in e), len(e))

    def test_parejas(self):
        for a, b in product(set(tuple(sorted(x)) for x in product(range(5), repeat=3)), repeat=2):
            p = g.parejas(a, b)
            self.assertTrue(all(abs(a[i]-b[j]) <= 1 for i, j in p))
            for lado in (0, 1):
                self.assertEqual(len({x[lado] for x in p}), len(p))
            self.assertEqual(len(p), max(sum(abs(x-y) <= 1 for x, y in zip(a, t))
                                         for t in permutations(b)))
        self.assertEqual(len(g.parejas([1, 2, 4, 6], [1, 5, 5, 7, 9])), 3)

    def test_suma(self):
        for a in product(range(4), repeat=5):
            valor, pasos = g.suma_golosa(a)
            self.assertEqual(valor, minimo_sumas(tuple(sorted(a))))
            h = list(a)
            for x, y in pasos:
                h.remove(x)
                h.remove(y)
                h.append(x+y)
            self.assertEqual(h, [sum(a)])


if __name__ == "__main__":
    unittest.main()
