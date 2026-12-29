from collections import deque

def fantasmagorico(G, A, B):
    fantasma = object()
    A, B = set(A), set(B)
    if not A or not B:
        return None

    # Copiamos el grafo
    G = {v: [vecino for vecino in vecinos] for v, vecinos in G.items()}

    # Conectamos el fantasma con todos los vértices de A
    G[fantasma] = [a for a in A]

    for a in A:
        G[a].append(fantasma)

    # Inicializamos BFS
    distancia = {v: float('inf') for v in G}
    pi = {v: None for v in G}

    distancia[fantasma] = 0
    cola = deque([fantasma])

    # Ejecutamos BFS
    while cola:
        u = cola.popleft()

        for v in G[u]:
            if distancia[v] == float('inf'):
                distancia[v] = distancia[u] + 1
                pi[v] = u
                cola.append(v)

    # Encontramos el vértice de B más cercano
    b = min(B, key=lambda v: distancia[v])

    if distancia[b] == float('inf'):
        return None

    # Recuperamos el vértice correspondiente de A
    actual = b

    while actual not in A:
        actual = pi[actual]

    a = actual

    return a, b
