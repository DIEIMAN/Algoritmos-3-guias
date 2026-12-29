"""Pruebas reproducibles con la biblioteca estándar. Ejecutar con python pruebas.py."""
from itertools import combinations, product
from collections import defaultdict
from random import Random
import unittest
import algoritmos as dyc


class Pruebas(unittest.TestCase):
    def test_dominante(self):
        self.assertTrue(dyc.izquierda_dominante([8, 6, 7, 4, 5, 1, 3, 2]))
        self.assertFalse(dyc.izquierda_dominante([8, 4, 7, 6, 5, 1, 3, 2]))
        for n in (1, 2, 4, 8):
            for a in product(range(3), repeat=n):
                esperado = all(sum(a[i:i+h]) > sum(a[i+h:i+2*h])
                               for h in (1, 2, 4) if h < n
                               for i in range(0, n, 2*h))
                self.assertEqual(dyc.izquierda_dominante(a), esperado)

    def test_espejo(self):
        for n in range(8):
            for a in combinations(range(-3, 10), n):
                validos = [i for i, x in enumerate(a, 1) if i == x]
                self.assertIn(dyc.espejo(a), validos or [None])

    def test_potencia(self):
        for a, b in product(range(-5, 6), range(40)):
            self.assertEqual(dyc.potencia(a, b), a**b)

    def test_diametro(self):
        hoja = (None, None)
        rama = ((hoja, None), (None, hoja))
        for t, d in [(None, 0), (hoja, 0), ((hoja, None), 1),
                     ((rama, None), 4), ((rama, rama), 6)]:
            self.assertEqual(dyc.diametro(t), d)

    def test_falsos(self):
        for n in (1, 2, 3, 5, 8, 17):
            for k in range(min(n*n, 5)+1):
                falsos = set(Random(n+k).sample(list(product(range(n), repeat=2)), k))

                def conj(i, j, a, b):
                    return not any(i <= x <= j and a <= y <= b for x, y in falsos)

                self.assertEqual(dyc.contar_falsos(n, conj), k)
                self.assertIn(dyc.buscar_falso(n, conj), falsos or {None})

    def test_maxima_e_inversiones(self):
        self.assertEqual(dyc.contarInversiones([]), 0)
        for n in range(1, 8):
            for a in product((-2, 0, 1), repeat=n):
                inv = sum(a[i] > a[j] for i, j in combinations(range(n), 2))
                mejor = max(sum(a[i:j]) for i, j in combinations(range(n+1), 2))
                self.assertEqual(dyc.contarInversiones(a), inv)
                self.assertEqual(dyc.maxima_subsecuencia(a), mejor)

    def test_matrices(self):
        a = [[1, 2, 0, 1], [0, 1, -1, 0], [1, 1, 0, 3], [0, 0, 0, 1]]
        p = [[int(i == j) for j in range(4)] for i in range(4)]
        s = [[0]*4 for _ in range(4)]
        for n in range(1, 33):
            p = [[sum(x*y for x, y in zip(f, c)) for c in zip(*a)] for f in p]
            s = [[x+y for x, y in zip(f, g)] for f, g in zip(s, p)]
            if n in (1, 2, 4, 8, 16, 32):
                self.assertEqual(dyc.suma_potencias(a, n), s)

    def test_merge(self):
        for n in range(1, 11):
            for mascara in range(1 << n):
                a = [x for x in range(n) if mascara & (1 << x)]
                b = [x for x in range(n) if x not in a]
                for i in range(1, n+1):
                    for f in (dyc.merge_por_rango, dyc.iesimoMerge):
                        self.assertEqual(f(a, b, i), i-1)

    def test_diferencia(self):
        for n in range(1, 6):
            for a, b in product(combinations(range(8), n), repeat=2):
                b = b[::-1]
                self.assertEqual(dyc.minDif(a, b), min(abs(x-y) for x, y in zip(a, b)))

    def test_ubicar(self):
        # Oráculo simulado para comprobar las respuestas, no los tiempos.
        for n in range(1, 50):
            a = [i % 9 for i in range(n)]
            for e in set(a):
                i = dyc.ubicar(a, e, lambda a, l, r, e: e in a[l:r+1])
                self.assertEqual(a[i], e)

    def test_encuentro(self):
        for n in range(1, 5):
            for x in combinations(range(7), n):
                for v in product(range(4), repeat=n):
                    opt = next((t for t in range(7) if any(
                        all(abs(p-y) <= s*t for p, s in zip(x, v))
                        for y in range(7))), None)
                    self.assertEqual(dyc.encuentroMinimo(x, v), opt)

    def test_tablero(self):
        for n in (1, 2, 4, 8, 16):
            for i, j in product(range(n), repeat=2):
                b = dyc.tablero(n, i+1, j+1)
                grupos = defaultdict(list)
                for x, y in product(range(n), repeat=2):
                    grupos[b[x][y]].append((x, y))
                self.assertEqual(grupos.pop(0), [(i, j)])
                self.assertEqual(set(grupos), set(range(1, (n*n-1)//3+1)))
                for grupo in grupos.values():
                    self.assertEqual(len(grupo), 3)
                    for eje in zip(*grupo):
                        self.assertEqual(max(eje)-min(eje), 1)


if __name__ == "__main__":
    unittest.main()
