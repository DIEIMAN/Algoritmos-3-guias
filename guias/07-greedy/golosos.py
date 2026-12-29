"""Práctica 7. Índices desde cero. Los grafos usan listas de adyacencia simétricas."""
from heapq import heapify, heappop, heappush, heapreplace


def caramelos(c, k, metodo="heap"):
    """1. Devuelve sabor e índices de k ocurrencias distintas."""
    if not 0 <= k <= len(c):
        raise ValueError("Cantidad inválida")
    if k == 0:
        return 0, []
    if metodo == "directo":
        libres = set(range(len(c)))
        ids = []
        for _ in range(k):
            i = max(libres, key=c.__getitem__)
            libres.remove(i)
            ids.append(i)
    elif metodo == "orden":
        ids = sorted(range(len(c)), key=c.__getitem__, reverse=True)[:k]
    elif metodo == "heap":
        h = [(c[i], i) for i in range(k)]
        heapify(h)
        for i in range(k, len(c)):
            if c[i] > h[0][0]:
                heapreplace(h, (c[i], i))
        ids = [i for _, i in h]
    else:
        raise ValueError("Método desconocido")
    return sum(c[i] for i in ids), ids


def ruta(x, capacidad, destino):
    """2. Estaciones ordenadas desde 0. Cuenta la carga inicial si hay viaje."""
    if destino == 0:
        return 0, []
    paradas = [0]
    i = 0
    while paradas[-1] + capacidad < destino:
        limite = paradas[-1] + capacidad
        while i + 1 < len(x) and x[i+1] <= limite:
            i += 1
        if x[i] == paradas[-1]:
            return None
        paradas.append(x[i])
    return len(paradas), paradas


def subconjunto_goloso(s, t):
    """3. Heurística del enunciado para positivos. Puede fallar."""
    elegidos = []
    for x in sorted(s, reverse=True):
        if x <= t:
            elegidos.append(x)
            t -= x
    return elegidos if t == 0 else None


def cubrimiento(adj):
    """4. Heurística de grado máximo. Desempata por índice."""
    vivos = set(range(len(adj)))
    elegidos = []
    while vivos:
        grado, v = max((sum(u in vivos for u in adj[i]), -i) for i in vivos)
        if grado == 0:
            break
        vivos.remove(-v)
        elegidos.append(-v)
    return elegidos


def deadlines(d):
    """5. Índices en orden de ejecución."""
    plan = []
    for i in sorted(range(len(d)), key=d.__getitem__):
        if len(plan) + 1 <= d[i]:
            plan.append(i)
    return plan


def producto(v, w):
    """6. Permutaciones de índices que minimizan el producto."""
    return (sorted(range(len(v)), key=v.__getitem__),
            sorted(range(len(w)), key=w.__getitem__, reverse=True))


def demoras(t):
    """7. Suma de tiempos de finalización y orden."""
    orden = sorted(range(len(t)), key=t.__getitem__)
    return sum((len(t)-i)*t[j] for i, j in enumerate(orden)), orden


def max_mex(a):
    """8. Valor máximo y permutación de los valores."""
    n = len(a)
    visto = [False]*(n+1)
    for x in a:
        if 0 <= x <= n:
            visto[x] = True
    m = visto.index(False)
    b = list(range(m))
    for x in a:
        if 0 <= x < m and visto[x]:
            visto[x] = False
        else:
            b.append(x)
    return m*(m+1)//2 + (n-m)*m, b


def coloreo(adj, orden):
    """9. Primer color disponible. El orden es una permutación."""
    n = len(adj)
    color = [-1]*n
    marca = [-1]*(n+1)
    for v in orden:
        for u in adj[v]:
            if color[u] >= 0:
                marca[color[u]] = v
        c = 0
        while marca[c] == v:
            c += 1
        color[v] = c
    return color


def caballeros(costos):
    """10. Pares (N, S). Devuelve índices para Norte y Sur."""
    orden = sorted(range(len(costos)), key=lambda i: costos[i][0]-costos[i][1])
    n = len(orden)//2
    return orden[:n], orden[n:]


def division(adj):
    """11. Devuelve dos listas de estudiantes."""
    grupo = [-1]*len(adj)
    cursos = ([], [])
    for v, vecinos in enumerate(adj):
        cuenta = [0, 0]
        for u in vecinos:
            if grupo[u] >= 0:
                cuenta[grupo[u]] += 1
        grupo[v] = int(cuenta[0] > cuenta[1])
        cursos[grupo[v]].append(v)
    return cursos


def parejas(a, b):
    """12. Habilidades ya ordenadas. Devuelve pares de índices."""
    i = j = 0
    resultado = []
    while i < len(a) and j < len(b):
        if a[i] + 1 < b[j]:
            i += 1
        elif b[j] + 1 < a[i]:
            j += 1
        else:
            resultado.append((i, j))
            i += 1
            j += 1
    return resultado


def suma_golosa(a):
    """13. Costo acumulado y secuencia de sumas."""
    h = list(a)
    heapify(h)
    costo = 0
    pasos = []
    while len(h) > 1:
        x, y = heappop(h), heappop(h)
        pasos.append((x, y))
        costo += x+y
        heappush(h, x+y)
    return costo, pasos
