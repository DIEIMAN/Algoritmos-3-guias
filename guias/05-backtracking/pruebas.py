"""Verificaciones de la práctica 5. Ejecutar con python pruebas.py."""
from itertools import combinations, permutations, product
from random import Random
from unittest import TestCase, main
from contextlib import redirect_stdout
from io import StringIO
import backtracking as bt


def arboles(i, j):
    if i > j:
        yield None
    for r in range(i, j+1):
        for a, b in product(arboles(i, r-1), arboles(r+1, j)):
            yield r, a, b


class Pruebas(TestCase):
    def test_sumas(self):
        for n in range(6):
            for c in product(range(3), repeat=n):
                for k in range(-1, sum(c)+2):
                    validos = {s for r in range(n+1) for s in combinations(range(1, n+1), r)
                               if sum(c[i-1] for i in s) == k}
                    for poda in (True, False):
                        self.assertEqual(bt.subset_sum(c, k, poda), bool(validos))
                    self.assertCountEqual(bt.subconjuntos(c, k), validos)

    def test_imprimir(self):
        for todos, salida in [(False, "[12]\n"), (True, "[12]\n[6, 6]\n")]:
            texto = StringIO()
            with redirect_stdout(texto):
                self.assertTrue(bt.imprimir([6, 12, 6], 12, todos))
            self.assertEqual(texto.getvalue(), salida)
        self.assertFalse(bt.imprimir([4], 3))

    def test_magicos(self):
        for n, cantidad in enumerate((1, 0, 8), 1):
            for modo in ("sin", "fila", "formula"):
                self.assertEqual(bt.magicos(n, modo)[0], cantidad)

    def test_maxi(self):
        azar = Random(5)
        for n in range(8):
            m = [[0]*n for _ in range(n)]
            for i in range(n):
                for j in range(i+1):
                    m[i][j] = m[j][i] = azar.randrange(10)

            def valor(s):
                return sum(m[i-1][j-1] for i in s for j in s)

            for k in range(n+1):
                posibles = list(combinations(range(1, n+1), k))
                for minimizar in (True, False):
                    costo, s = bt.maxi_subconjunto(m, k, minimizar)
                    self.assertIn(tuple(s), posibles)
                    self.assertEqual(costo, valor(s))
                    self.assertEqual(costo, (min if minimizar else max)(map(valor, posibles)))

    def test_grafos(self):
        for n in range(6):
            pares = list(combinations(range(n), 2))
            for mascara in range(1 << len(pares)):
                adj = [[] for _ in range(n)]
                for i, (u, v) in enumerate(pares):
                    if mascara & (1 << i):
                        adj[u].append(v)
                        adj[v].append(u)
                for k in range(4):
                    def valido(c):
                        return all(c[u] != c[v] for u in range(n) for v in adj[u])
                    existe = any(valido(c) for c in product(range(k), repeat=n))
                    c = bt.coloreo(adj, k)
                    self.assertEqual(c is not None, existe)
                    if existe:
                        self.assertTrue(valido(c) and all(0 <= x < k for x in c))
                matching = n % 2 == 0 and any(
                    all(p[i+1] in adj[p[i]] for i in range(0, n, 2))
                    for p in permutations(range(n)))
                self.assertEqual(bt.parejas(adj), matching)
        self.assertTrue(bt.parejas([[1, 2], [0, 3], [0], [1, 4], [3, 5], [4]]))

    def test_viajante(self):
        azar = Random(14)
        for n in range(2, 8):
            w = [[azar.randrange(10) for _ in range(n)] for _ in range(n)]

            def costo(p):
                return sum(w[p[i-1]][p[i]] for i in range(n))
            valor, ruta = bt.viajante(w)
            self.assertEqual(sorted(ruta), list(range(1, n+1)))
            self.assertEqual(valor, costo([x-1 for x in ruta]))
            self.assertEqual(valor, min(map(costo, permutations(range(n)))))

    def test_palabras(self):
        dic = {"a", "ab", "c", "bcx", "TDA", "es", "la", "mejor", "materia", "del", "DC"}
        for s, esperado in [("", True), ("abcx", True), ("abz", False),
                            ("TDAeslamejormateriadelDC", True), ("nosvemoc", False)]:
            self.assertEqual(bt.palabras(s, dic.__contains__), esperado)

    def test_abb(self):
        for frec in ([], [0], [2, 1, 5, 10], [3, 0, 1, 1, 0, 5]):
            valor, arbol = bt.abb_optimo(frec)
            todos = list(arboles(1, len(frec)))
            self.assertIn(arbol, todos)
            self.assertEqual(valor, bt.costo_abb(arbol, frec))
            self.assertEqual(valor, min(bt.costo_abb(t, frec) for t in todos))
        self.assertEqual(bt.abb_optimo([2, 1, 5, 10])[0], 30)

    def test_cadenas(self):
        for n in range(1, 15):
            def valida(c):
                return all(x in {a+b for a in c[:i] for b in c[:i]}
                           for i, x in enumerate(c) if i)
            c = bt.cadena_adicion(n)
            self.assertTrue(c == sorted(set(c)) and c[0] == 1 and c[-1] == n and valida(c))
            for r in range(len(c)-2):
                self.assertFalse(any(valida((1,)+s+(n,))
                                     for s in combinations(range(2, n), r)))


if __name__ == "__main__":
    main()
