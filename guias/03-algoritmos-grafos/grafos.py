"""Práctica 3. Grafos simples no dirigidos con vértices 0, ..., n-1."""
from collections import deque


def listas(n, aristas):
    adj = [[] for _ in range(n)]
    for u, v in aristas:
        adj[u].append(v)
        adj[v].append(u)
    return adj


def triangulo_matriz(n, aristas):
    """Ej. 2. Examina una vez cada terna de vértices distintos."""
    a = [[0] * n for _ in range(n)]
    for u, v in aristas:
        a[u][v] = a[v][u] = 1
    for v in range(n):
        for w in range(v + 1, n):
            for z in range(w + 1, n):
                if a[v][w] * a[w][z] * a[v][z]:
                    return True
    return False


def triangulo_marcas(n, aristas):
    """Ej. 2. aristas es una secuencia que se puede recorrer varias veces."""
    adj = listas(n, aristas)
    marca = [False] * n
    for v in range(n):
        for u in adj[v]:
            marca[u] = True
        for w, z in aristas:
            if marca[w] and marca[z]:
                return True
        for u in adj[v]:
            marca[u] = False
    return False


def biparticion(adj):
    """Ej. 10. Devuelve (True, (A, B)) o (False, ciclo cerrado impar)."""
    n = len(adj)
    color = [-1] * n
    padre = [-1] * n
    for raiz in range(n):
        if color[raiz] != -1:
            continue
        color[raiz] = 0
        # Una pila de iteradores reproduce el orden del DFS recursivo.
        pila = [(raiz, iter(adj[raiz]))]
        while pila:
            v, vecinos = pila[-1]
            w = next(vecinos, None)
            if w is None:
                pila.pop()
            elif color[w] == -1:
                color[w] = 1 - color[v]
                padre[w] = v
                pila.append((w, iter(adj[w])))
            elif color[v] == color[w]:
                # El primer conflicto se detecta desde el descendiente.
                ciclo = [v]
                while ciclo[-1] != w:
                    ciclo.append(padre[ciclo[-1]])
                return False, ciclo + [v]
    return True, ([v for v in range(n) if color[v] == 0],
                  [v for v in range(n) if color[v] == 1])


def componentes(adj):
    """Ej. 15. Devuelve (cantidad, tamaños), por orden de descubrimiento."""
    visto = [False] * len(adj)
    tamanos = []
    for r in range(len(adj)):
        if visto[r]:
            continue
        cola = deque([r])
        visto[r] = True
        tam = 0
        while cola:
            u = cola.popleft()
            tam += 1
            for v in adj[u]:
                if not visto[v]:
                    visto[v] = True
                    cola.append(v)
        tamanos.append(tam)
    return len(tamanos), tamanos


def ciclo_minimo_par(adj):
    """Ej. 17e. Precondición: existe un ciclo y la cintura es par."""
    mejor = float("inf")
    for raiz in range(len(adj)):
        nivel = [-1] * len(adj)
        padre = [-1] * len(adj)
        nivel[raiz] = 0
        cola = deque([raiz])
        while cola:
            u = cola.popleft()
            for v in adj[u]:
                if nivel[v] == -1:
                    padre[v] = u
                    nivel[v] = nivel[u] + 1
                    cola.append(v)
                elif v != padre[u]:
                    mejor = min(mejor, nivel[u] + nivel[v] + 1)
                    cola.clear()
                    break
    return mejor


if __name__ == "__main__":
    for aristas in [[(0, 1), (1, 2), (2, 3), (3, 0)],
                    [(0, 1), (2, 3), (3, 4), (4, 2)]]:
        grafo = listas(5, aristas)
        print("Bipartición o ciclo:", biparticion(grafo))
        print("Componentes:", componentes(grafo))
