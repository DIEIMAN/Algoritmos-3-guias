"""Verificación exhaustiva de los ejercicios 2, 10, 15 y 17, sin dependencias."""
from collections import Counter
from itertools import combinations
from grafos import (listas, triangulo_matriz, triangulo_marcas, biparticion,
                    componentes, ciclo_minimo_par)


def cintura(adj, aristas):
    # Para cada arista uv, calcular la distancia u-v sin usar esa arista.
    mejor = float("inf")
    for a, b in aristas:
        distancia = {a: 0}
        cola = [a]
        for x in cola:
            for y in adj[x]:
                if (x, y) != (a, b) and y not in distancia:
                    distancia[y] = distancia[x] + 1
                    cola.append(y)
        if b in distancia:
            mejor = min(mejor, distancia[b] + 1)
    return mejor


def verificar(n, aristas):
    adj = listas(n, aristas)
    g = cintura(adj, aristas)
    assert triangulo_matriz(n, aristas) == (g == 3)
    assert triangulo_marcas(n, aristas) == (g == 3)
    if g != float("inf") and g % 2 == 0:
        assert ciclo_minimo_par(adj) == g

    # Etiquetar componentes fusionando clases, sin hacer un recorrido.
    clase = list(range(n))
    for u, v in aristas:
        a, b = clase[u], clase[v]
        clase = [a if k == b else k for k in clase]
    esperado = list(Counter(clase).values())
    assert componentes(adj) == (len(esperado), esperado)

    ok, resultado = biparticion(adj)
    if ok:
        a, b = map(set, resultado)
        assert not a & b and a | b == set(range(n))
        assert all((u in a) != (v in a) for u, v in aristas)
    else:
        c = resultado
        assert len(c) >= 4 and len(c) % 2 == 0 and c[0] == c[-1]
        assert len(set(c[:-1])) == len(c)-1
        assert all(v in adj[u] for u, v in zip(c, c[1:]))
    return g


if __name__ == "__main__":
    total = pares = 0
    for n in range(7):
        posibles = list(combinations(range(n), 2))
        for mascara in range(1 << len(posibles)):
            aristas = [e for i, e in enumerate(posibles) if mascara & (1 << i)]
            g = verificar(n, aristas)
            total += 1
            pares += g != float("inf") and g % 2 == 0
    print(total, "grafos verificados,", pares, "con cintura par")
