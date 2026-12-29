"""Comparaciones con enumeraciones independientes en instancias chicas."""
import unittest
from itertools import combinations, combinations_with_replacement, permutations, product
from math import inf
from random import Random
import dinamica as pd


def partes(n):
    for r in range(n+1):
        yield from combinations(range(n), r)


class Pruebas(unittest.TestCase):
    def test_01_ejercito(self):
        a, b = 1, 1
        for i in range(40):
            self.assertEqual((pd.ejercito(i), pd.ejercito_td(i)), (a, a))
            a, b = b, a+b

    def test_02_vacaciones(self):
        for dias in product(range(4), repeat=4):
            def valido(plan):
                return all(x == 0 or (dias[i] & x and (not i or plan[i-1] != x))
                           for i, x in enumerate(plan))
            opt = min(p.count(0) for p in product(range(3), repeat=4) if valido(p))
            valor, plan = pd.vacaciones_td(dias)
            self.assertTrue(valido(plan) and len(plan) == 4)
            self.assertEqual((valor, plan.count(0), pd.vacaciones(dias)), (opt,)*3)

    def test_03_subconjuntos(self):
        for c in product(range(4), repeat=4):
            sumas = {sum(c[i] for i in s) for s in partes(len(c))}
            for k in range(14):
                self.assertEqual(pd.subconjuntos(c, k), k in sumas)

    def test_04_caminos(self):
        aristas = list(combinations(range(5), 2))
        for mask in range(1 << len(aristas)):
            adj = [[] for _ in range(5)]
            for i, (u, v) in enumerate(aristas):
                if mask & (1 << i):
                    adj[u].append(v)
            esperado = 0
            for s in partes(3):
                ruta = [0]+[i+1 for i in s]+[4]
                esperado += all(y in adj[x] for x, y in zip(ruta, ruta[1:]))
            for f in (pd.caminos_td, pd.caminos):
                self.assertEqual(f(adj, 0, 4), esperado)
                self.assertEqual(f(adj, 2, 2), 1)

    def test_05_pago(self):
        for b in combinations_with_replacement(range(1, 6), 4):
            pagos = [(sum(b[i] for i in s), len(s)) for s in partes(len(b))]
            for c in range(22):
                esperado = min((x for x in pagos if x[0] >= c), default=(inf, inf))
                self.assertEqual(pd.optipago(b, c), esperado)
                for memo in (False, True):
                    self.assertEqual(pd.optipago_rec(b, c, memo), esperado)
        self.assertEqual(pd.optipago([2, 3, 5, 10, 20, 20], 14), (15, 2))

    def test_05_prefijo(self):
        b = [6, 6, 10]
        self.assertEqual(pd.optipago_prefijo(b, 2, 10), (12, 2))
        self.assertEqual(pd.optipago_prefijo(b, 3, 10), (10, 1))
        self.assertEqual(pd.optipago_prefijo(b, 0, -1), (0, 0))

    def test_06_astro(self):
        planes = [s for s in product((-1, 0, 1), repeat=5)
                  if sum(s) == 0 and all(sum(s[:i]) >= 0 for i in range(6))]
        for p in product(range(3), repeat=5):
            opt = max(-sum(x*y for x, y in zip(s, p)) for s in planes)
            self.assertEqual((pd.astro(p), pd.astro_td(p)), (opt, opt))

    def test_07_cortes(self):
        def costo(orden):
            limites = [0, 10]
            valor = 0
            for x in orden:
                valor += min(y for y in limites if y > x)-max(y for y in limites if y < x)
                limites.append(x)
            return valor
        for c in [(), (4,), (2, 4, 7), (1, 6, 5, 4, 9)]:
            self.assertEqual(pd.cortes(10, c), min(map(costo, permutations(c))))

    def test_08_horizonte(self):
        azar = Random(8)
        for _ in range(100):
            h = [azar.randrange(5) for _ in range(7)]
            a = [azar.randrange(1, 12) for _ in h]
            esperado = max(sum(a[i] for i in s) for s in partes(len(h))
                           if all(h[x] < h[y] for x, y in zip(s, s[1:])))
            self.assertEqual(pd.horizonte(h, a), esperado)
        self.assertEqual(pd.horizonte([1,10,5,3,9,1],[50,10,10,15,20,10]),85)

    def test_09_vida(self):
        azar = Random(9)
        for m, n in product(range(1, 5), repeat=2):
            for _ in range(20):
                a = [[azar.randrange(-7, 8) for _ in range(n)] for _ in range(m)]
                def necesaria(abajo):
                    i = j = 0
                    suma = a[0][0]
                    minimo = min(0, suma)
                    for t in range(m+n-2):
                        i += t in abajo
                        j += t not in abajo
                        suma += a[i][j]
                        minimo = min(minimo, suma)
                    return 1-minimo
                self.assertEqual(pd.vida(a), min(map(necesaria, combinations(range(m+n-2), m-1))))

    def test_10_cajas(self):
        azar = Random(10)
        for _ in range(150):
            w = [azar.randrange(1, 10) for _ in range(7)]
            s = [azar.randrange(20) for _ in w]
            esperado = max(len(p) for p in partes(7)
                           if all(sum(w[j] for j in p if j > i) <= s[i] for i in p))
            self.assertEqual(pd.cajas(w, s), esperado)

    def test_11_operaciones(self):
        def evaluar(v, ops):
            a = v[0]
            for b, op in zip(v[1:], ops):
                a = a+b if op == "+" else a*b if op == "*" else a**b
            return a
        for v in product(range(3), repeat=4):
            posibles = {evaluar(v, ops) for ops in product("+*^", repeat=3)}
            for w in range(12):
                ops = pd.operaciones(v, w)
                self.assertEqual(ops is not None, w in posibles)
                if ops is not None:
                    self.assertEqual(len(ops), len(v)-1)
                    self.assertEqual(evaluar(v, ops), w)
        self.assertEqual(evaluar([3,1,5,2,1], pd.operaciones([3,1,5,2,1], 400)), 400)

    def test_12_dados(self):
        for n, k in product(range(5), range(1, 6)):
            caras = range(1, k+1)
            for dist in (False, True):
                tiradas = product(caras, repeat=n) if dist else combinations_with_replacement(caras, n)
                sumas = list(map(sum, tiradas))
                for s in range(n*k+2):
                    self.assertEqual(pd.dados(n, s, k, dist), sumas.count(s))

    def test_13_legiones(self):
        for p, d in product(range(5), repeat=2):
            filas = ["".join("P" if i in s else "D" for i in range(p+d))
                     for s in combinations(range(p+d), p)]
            for a, b in product(range(4), repeat=2):
                esperado = sum("P"*(a+1) not in f and "D"*(b+1) not in f for f in filas)
                self.assertEqual(pd.legiones(p, d, a, b), esperado)

    def test_14_granjero(self):
        azar = Random(14)
        for n, m, k in product(range(1, 6), range(1, 5), range(5)):
            a = [[azar.randrange(10) for _ in range(m)] for _ in range(n)]
            def valido(p):
                return all(abs(x-y) == 1 for x, y in zip(p, p[1:]))
            def valor(p):
                return sum(a[i][x] for i, x in enumerate(p))
            mejor = max((valor(p) for p in product(range(m), repeat=n)
                         if valido(p) and valor(p) % (k+1) == 0), default=None)
            respuesta = pd.granjero(a, k)
            if mejor is None:
                self.assertIsNone(respuesta)
            else:
                total, p = respuesta
                self.assertTrue(valido(p) and len(p) == n)
                self.assertEqual((total, valor(p)), (mejor, mejor))


if __name__ == "__main__":
    unittest.main()
