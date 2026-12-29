"""Práctica 8. Vértices 0..n-1, arcos (origen, destino, peso).
Los ejercicios 11 y 14 reciben cada arista no dirigida una sola vez.
Los índices de aristas corresponden al orden de entrada.
"""
from collections import deque
from heapq import heappush, heappop
from fractions import Fraction
from math import inf


def _bfs(s, fin, vecinos):
    padre = {s: None}
    cola = deque([s])
    while cola:
        u = cola.popleft()
        if fin(u):
            camino = []
            while u is not None:
                camino.append(u)
                u = padre[u]
            return camino[::-1]
        for v in vecinos(u):
            if v not in padre:
                padre[v] = u
                cola.append(v)
    return None


def grilla(a, k, inicio, w):
    """2. Cantidad de movimientos o None."""
    def vecinos(estado):
        i, j, r = estado
        for x, y in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)):
            if 0 <= x < len(a) and 0 <= y < len(a[0]):
                yield x, y, (r+a[x][y]) % k
    i, j = inicio
    p = _bfs((i, j, a[i][j]), lambda v: v[2] == w, vecinos)
    return len(p)-1 if p else None


def _ady(n, e):
    g = [[] for _ in range(n)]
    for u, v, c in e:
        g[u].append((v, c))
    return g


def _ruta(p, s, t):
    camino = [t]
    while t != s:
        t = p[t]
        if t is None:
            return None
        camino.append(t)
    return camino[::-1]


def dag(n, e, s, maximo=False):
    """3. Distancias y padres. Requiere un DAG."""
    g = _ady(n, e)
    entrada = [0]*n
    for _, v, _ in e:
        entrada[v] += 1
    cola = deque(i for i in range(n) if not entrada[i])
    d, p = [inf]*n, [None]*n
    d[s] = 0
    while cola:
        u = cola.popleft()
        for v, c in g[u]:
            valor = d[u] + (-c if maximo else c)
            if valor < d[v]:
                d[v], p[v] = valor, u
            entrada[v] -= 1
            if entrada[v] == 0:
                cola.append(v)
    if any(entrada):
        raise ValueError("Hay un ciclo")
    return ([-x for x in d] if maximo else d), p


def _bellman(n, e, d, p):
    """Relaja in situ. Devuelve los destinos mejorados en la última pasada."""
    for _ in range(n):
        cambios = set()
        for u, v, c in e:
            if d[u]+c < d[v]:
                d[v], p[v] = d[u]+c, u
                cambios.add(v)
        if not cambios:
            return set()
    return cambios


def peaje(costos, viajes, mixtas=()):
    """4. True si existe negocio. viajes contiene las conexiones directas."""
    n, mixtas = len(costos), set(mixtas)
    def paso(j, b):
        c = costos[j]
        if j in mixtas and b:
            c = -c
        return 2*j + int(c >= 0), c
    arcos = []
    for i, j, w in viajes:
        for b in (0, 1):
            v, c = paso(j, b)
            arcos.append((2*i+b, v, w+c))
    d = [inf]*(2*n)
    for i in range(n):
        v, c = paso(i, 1)
        d[v] = c
    return bool(_bellman(2*n, arcos, d, [None]*(2*n)))


def _dijkstra(g, s):
    d, padre = [inf]*len(g), [None]*len(g)
    d[s] = 0
    h = [(0, s)]
    while h:
        a, u = heappop(h)
        if a != d[u]:
            continue
        for v, c in g[u]:
            if a+c < d[v]:
                d[v], padre[v] = a+c, u
                heappush(h, (a+c, v))
    return d, padre


def _dos(n, e, s, t):
    return (_dijkstra(_ady(n, e), s),
            _dijkstra(_ady(n, ((v, u, c) for u, v, c in e)), t))


def sin_eficientes(n, e, s, t):
    """5. Pesos estrictamente positivos. Retorna costo y camino."""
    (a, _), (b, _) = _dos(n, e, s, t)
    if a[t] == inf:
        return None
    resto = [(u, v, c) for u, v, c in e if a[u]+c+b[v] != a[t]]
    d, p = _dijkstra(_ady(n, resto), s)
    return (d[t], _ruta(p, s, t)) if d[t] < inf else None


def acotado(n, e, s, t, limite):
    """6. Índice de arista de mayor peso admisible."""
    (a, _), (b, _) = _dos(n, e, s, t)
    return max((i for i, (u, v, c) in enumerate(e) if a[u]+c+b[v] <= limite),
               key=lambda i: e[i][2], default=None)


def cuasi(n, e, s, t):
    """7. Peso y recorrido con a lo sumo un paso negativo."""
    (a, p), (b, q) = _dos(n, [x for x in e if x[2] >= 0], s, t)
    mejor, puente = a[t], None
    for u, v, c in e:
        if c < 0 and a[u]+c+b[v] < mejor:
            mejor, puente = a[u]+c+b[v], (u, v)
    if puente is None:
        return (mejor, _ruta(p, s, t)) if mejor < inf else None
    u, v = puente
    return mejor, _ruta(p, s, u) + _ruta(q, t, v)[::-1]


def criticas(n, e, s, t):
    """8. Índices de aristas críticas, con pesos positivos."""
    (a, _), (b, _) = _dos(n, e, s, t)
    if a[t] == inf:
        return []
    ids = [i for i, (u, v, c) in enumerate(e) if a[u]+c+b[v] == a[t]]
    ids.sort(key=lambda i: a[e[i][0]])
    f, h = [0]*n, [0]*n
    f[s] = h[t] = 1
    for i in ids:
        u, v, _ = e[i]
        f[v] += f[u]
    for i in reversed(ids):
        u, v, _ = e[i]
        h[u] += h[v]
    return [i for i in ids if f[e[i][0]]*h[e[i][1]] == f[t]]


def _floyd(n, e, dirigido=False):
    d = [[inf]*n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
    for u, v, c in e:
        d[u][v] = min(d[u][v], c)
        if not dirigido:
            d[v][u] = d[u][v]
    for k in range(n):
        for a in d:
            for j in range(n):
                a[j] = min(a[j], a[k]+d[k][j])
    return d


def eficiencia(n, e, simples=False):
    """9. Cantidad de pares por arista. Sin ciclos negativos.
    simples=True enumera caminos simples mínimos sólo si hay ciclos de costo cero.
    """
    d = _floyd(n, e, True)
    if not simples or not any(c+d[v][u] == 0 for u, v, c in e):
        return [sum(d[s][t] < inf and d[s][u]+c+d[v][t] == d[s][t]
                    for s in range(n) for t in range(n)) for u, v, c in e]
    g = [[] for _ in range(n)]
    for i, (u, v, c) in enumerate(e):
        g[u].append((i, v, c))
    pares = [set() for _ in e]
    def visitar(u):
        for i, v, c in g[u]:
            if v not in vistos and d[s][u]+c == d[s][v]:
                vistos.add(v)
                camino.append(i)
                for j in camino:
                    pares[j].add((s, v))
                visitar(v)
                camino.pop()
                vistos.remove(v)
    for s in range(n):
        vistos, camino = {s}, []
        visitar(s)
    return list(map(len, pares))


def mas_eficiente(n, e, simples=True):
    """9. Índice de una arista óptima. Por defecto se usan caminos simples."""
    conteo = eficiencia(n, e, simples)
    return max(range(len(e)), key=conteo.__getitem__, default=None)


def _alcance(g, semillas):
    vistos = set(semillas)
    pila = list(vistos)
    while pila:
        for v, _ in g[pila.pop()]:
            if v not in vistos:
                vistos.add(v)
                pila.append(v)
    return vistos


def puntajes(n, e):
    """10a. Puntaje máximo de 0 a n-1, inf o None."""
    d = [inf]*n
    d[0] = 0
    cambio = _bellman(n, [(u, v, -c) for u, v, c in e], d, [None]*n)
    if n-1 in _alcance(_ady(n, e), cambio):
        return inf
    return -d[-1] if d[-1] < inf else None


def testigo_puntajes(n, e):
    """10b. Tres listas de índices de arcos (entrada, ciclo, salida) o None."""
    salida = [[] for _ in range(n)]
    for i, (u, v, _) in enumerate(e):
        salida[u].append((v, i))
    utiles = _alcance(_ady(n, ((v, u, c) for u, v, c in e)), [n-1])
    d = [-inf]*n
    d[0] = 0
    filas = []
    for _ in range(n):
        nuevo = d.copy()
        padre = [None]*n
        for i, (u, v, c) in enumerate(e):
            if v in utiles and d[u]+c > nuevo[v]:
                nuevo[v], padre[v] = d[u]+c, i
        if nuevo == d:
            return None
        filas.append(padre)
        d = nuevo
    v = next(x for x in utiles if padre[x] is not None)
    pasos = []
    for fila in reversed(filas):
        i = fila[v]
        pasos.append(i)
        v = e[i][0]
    pasos.reverse()
    primera = {0: 0}
    for j, i in enumerate(pasos, 1):
        v = e[i][1]
        if v in primera:
            inicio = primera[v]
            # BFS de salida, preservando la identidad de los arcos paralelos.
            cola = deque([v])
            previo = {v: None}
            while n-1 not in previo:
                for w, arco in salida[cola.popleft()]:
                    if w not in previo:
                        previo[w] = arco
                        cola.append(w)
            fin = []
            x = n-1
            while x != v:
                arco = previo[x]
                fin.append(arco)
                x = e[arco][0]
            return pasos[:inicio], pasos[inicio:j], fin[::-1]
        primera[v] = j


def depositos(n, e, fuentes, q):
    """11. Distancias, índices inútiles, mejor par nuevo y máximo resultante."""
    fuentes = set(fuentes)
    g = _ady(n, e + [(v, u, c) for u, v, c in e])
    d = [0 if v in fuentes else inf for v in range(n)]
    libre = set(range(n))
    while libre:
        u = min(libre, key=d.__getitem__)
        libre.remove(u)
        for v, c in g[u]:
            d[v] = min(d[v], d[u]+c)
    inutiles = [i for i, (u, v, c) in enumerate(e)
                if d[u] == inf or abs(d[u]-d[v]) != c]
    dist = _floyd(n, e)
    existentes = {tuple(sorted((u, v))) for u, v, _ in e}
    otros = set(range(n))-fuentes
    mejor, par = inf, None
    for a in otros:
        for b in otros:
            if a >= b or (a, b) in existentes:
                continue
            valor = max(min(d[x], d[a]+q+dist[b][x], d[b]+q+dist[a][x]) for x in otros)
            if par is None or valor < mejor:
                mejor, par = valor, (a, b)
    return d, inutiles, par, mejor if par else None


def comidas(mascaras, e, k):
    """12. Máscaras enteras por puesto, el puesto 0 está cerrado."""
    g = _ady(len(mascaras), e + [(v, u, c) for u, v, c in e])
    d = {(0, 0): 0}
    h = [(0, 0, 0)]
    while h:
        a, u, r = heappop(h)
        if a != d[u, r]:
            continue
        if u == len(g)-1 and r == (1 << k)-1:
            return a
        for v, c in g[u]:
            b = r | (mascaras[v] if v else 0)
            if a+c < d.get((v, b), inf):
                d[v, b] = a+c
                heappush(h, (a+c, v, b))
    return None


def mixto(na, e, s, t):
    """13. A = 0..na-1. Diccionarios para ignorar los aislados de B."""
    internos, cruces, riesgos = [], [], []
    for u, v, c in e:
        (internos if v < na else cruces if u < na else riesgos).append((u, v, c))
    nodos = {v for u, v, _ in e for v in (u, v)} | {s, t}
    d, p = dict.fromkeys(nodos, inf), dict.fromkeys(nodos)
    d[s] = 0
    if s < na:
        a, padres = dag(na, internos, s)
        d.update(enumerate(a))
        p.update(enumerate(padres))
    for u, v, c in cruces:
        if d[u]+c < d[v]:
            d[v], p[v] = d[u]+c, u
    if riesgos:
        cambios = _bellman(len({x for u, v, _ in riesgos for x in (u, v)}), riesgos, d, p)
        g = {x: [] for x in nodos}
        for u, v, c in riesgos:
            g[u].append((v, c))
        if t in _alcance(g, cambios):
            return -inf, None
    return d[t], _ruta(p, s, t)


def geodesico(n, e, conjunto):
    """14. Grafo no dirigido, conexo, sin ciclos negativos."""
    d = _floyd(n, e)
    return all(any(d[u][x]+d[x][v] == d[u][v] for u in conjunto for v in conjunto)
               for x in range(n))


def proyecto(t, requisitos):
    """15. Las etapas vienen en orden topológico."""
    inicio, resto = [0]*len(t), [0]*len(t)
    for v, pred in enumerate(requisitos):
        inicio[v] = max((inicio[u]+t[u] for u in pred), default=0)
    for v in reversed(range(len(t))):
        for u in requisitos[v]:
            resto[u] = max(resto[u], resto[v]+t[v])
    return [v for v in range(len(t)) if inicio[v]+t[v]+resto[v] == inicio[-1]]


def par(g, s, t):
    """16. Listas de vecinos de un digrafo sin pesos."""
    camino = _bfs((s, 0), lambda x: x == (t, 0),
                  lambda x: ((v, 1-x[1]) for v in g[x[0]]))
    return [u for u, _ in camino] if camino else None


def superadoras(n, e, s, t, candidatas):
    """17. Cada propuesta se evalúa por separado."""
    (a, _), (b, _) = _dos(n, e, s, t)
    return [i for i, (u, v, c) in enumerate(candidatas) if a[u]+c+b[v] < a[t]]


def multiplicativo(n, e, s, t):
    """18. Dijkstra con productos exactos de los factores recibidos (> 1)."""
    g = _ady(n, ((u, v, Fraction(c)) for u, v, c in e))
    d, p = [inf]*n, [None]*n
    d[s] = 1
    h = [(1, s)]
    while h:
        a, u = heappop(h)
        if a != d[u]:
            continue
        if u == t:
            break
        for v, c in g[u]:
            producto = a*c
            if producto < d[v]:
                d[v], p[v] = producto, u
                heappush(h, (producto, v))
    return _ruta(p, s, t)


def multiplo(d, s):
    """19. Cadena decimal mínima o None."""
    padre = {(0, 0): None}
    cola = deque([(0, 0)])
    while cola:
        r, a = cola.popleft()
        if (r, a) == (0, s):
            cifras = []
            estado = (r, a)
            while padre[estado] is not None:
                estado, x = padre[estado]
                cifras.append(str(x))
            return ''.join(reversed(cifras))
        for x in range(0 if a else 1, min(9, s-a)+1):
            v = ((10*r+x) % d, a+x)
            if v not in padre:
                padre[v] = ((r, a), x)
                cola.append(v)
    return None


def vuelto(monedas, v):
    """20. Devuelve una lista mínima de monedas o None."""
    p = _bfs(0, lambda x: x == v, lambda x: (x+c for c in monedas if x+c <= v))
    return [b-a for a, b in zip(p, p[1:])] if p else None
