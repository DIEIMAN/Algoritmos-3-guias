"""Práctica 9. Índices desde cero, capacidades enteras, fuente y destino distintos."""
from collections import deque
from math import isqrt


class Red:
    """Edmonds-Karp. Cada arco conserva su propia inversa, incluso si hay antiparalelos."""
    def __init__(self):
        self.g = {}

    def arco(self, u, v, capacidad):
        if capacidad < 0:
            raise ValueError("Capacidad negativa")
        ida = [v, capacidad, None]
        vuelta = [u, 0, ida]
        ida[2] = vuelta
        self.g.setdefault(u, []).append(ida)
        self.g.setdefault(v, []).append(vuelta)
        return vuelta  # vuelta[1] es el flujo del arco original

    def corte(self, s):
        vistos = {s}
        cola = deque([s])
        while cola:
            for v, r, _ in self.g.get(cola.popleft(), []):
                if r > 0 and v not in vistos:
                    vistos.add(v)
                    cola.append(v)
        return vistos

    def aumentar(self, s, t):
        """Devuelve el incremento de valor. En una red nueva da el máximo."""
        if s == t:
            raise ValueError("Se requieren terminales distintos")
        total = 0
        while True:
            padre = {s: None}
            cola = deque([s])
            while cola and t not in padre:
                for a in self.g.get(cola.popleft(), []):
                    if a[1] > 0 and a[0] not in padre:
                        padre[a[0]] = a
                        cola.append(a[0])
            if t not in padre:
                return total
            camino = []
            v = t
            while v != s:
                a = padre[v]
                camino.append(a)
                v = a[2][0]
            delta = min(a[1] for a in camino)
            for a in camino:
                a[1] -= delta
                a[2][1] += delta
            total += delta


def disjuntos(arcos, s, t):
    r = Red()
    for u, v in arcos:
        r.arco(u, v, 1)
    return r.aumentar(s, t)


def popular(n, calles, s, t):
    """4. Cantidad de viajes y un conjunto mínimo de intersecciones."""
    r = Red()
    for i in range(n):
        if i not in (s, t):
            r.arco((i, 0), (i, 1), 1)
    dobles = calles + [(v, u) for u, v in calles]
    for u, v in dobles:
        r.arco((u, 1), (v, 0), n+1)
    r.aumentar((t, 1), (s, 0))
    lado = r.corte((t, 1))
    return disjuntos(dobles, s, t), {i for i in range(n) if i not in (s, t)
                                     and (i, 0) in lado and (i, 1) not in lado}


def asignar(a, b, cupos):
    """Red bipartita. Devuelve valor y cantidades positivas por par."""
    r = Red()
    for i, x in enumerate(a):
        r.arco('s', ('i', i), x)
    for j, x in enumerate(b):
        r.arco(('j', j), 't', x)
    refs = {(i, j): r.arco(('i', i), ('j', j), x) for (i, j), x in cupos.items()}
    valor = r.aumentar('s', 't')
    return valor, {ij: a[1] for ij, a in refs.items() if a[1]}


def matching(n, m, pares):
    return list(asignar([1]*n, [1]*m, {p: 1 for p in pares})[1])


def casamiento(f, m, c):
    valor, asignacion = asignar(f, m, {(i, j): x for i, fila in enumerate(c)
                                       for j, x in enumerate(fila)})
    return asignacion if valor == sum(f) else None


def matriz(filas, columnas):
    if sum(filas) != sum(columnas):
        return None
    c = [[min(x, y) for y in columnas] for x in filas]
    a = casamiento(filas, columnas, c)
    return [[a.get((i, j), 0) for j in range(len(columnas))] for i in range(len(filas))]


def hospital(periodos, disponibles, limite):
    """Días identificados con etiquetas únicas entre períodos."""
    r, refs = Red(), {}
    periodo = {d: k for k, dias in enumerate(periodos) for d in dias}
    for d in periodo:
        r.arco(('d', d), 't', 1)
    for i, dias in enumerate(disponibles):
        r.arco('s', i, limite)
        for k in range(len(periodos)):
            r.arco(i, ('p', i, k), 1)
        for d in set(dias) & periodo.keys():
            refs[i, d] = r.arco(('p', i, periodo[d]), ('d', d), 1)
    if r.aumentar('s', 't') != len(periodo):
        return None
    return {d: i for (i, d), a in refs.items() if a[1]}


def realizar(grados):
    entradas = [a for a, b in grados]
    salidas = [b for a, b in grados]
    n = len(grados)
    if sum(entradas) != sum(salidas) or any(x < 0 or x >= n for x in entradas+salidas):
        return None
    valor, arcos = asignar(salidas, entradas, {(i, j): 1 for i in range(n)
                                              for j in range(n) if i != j})
    return list(arcos) if valor == sum(entradas) else None


def eulerizar(n, libres, fijas):
    """Orientaciones de las aristas libres o None. Se exige conexión subyacente."""
    g = [[] for _ in range(n)]
    entrada = [0]*n
    for u, v in libres+fijas:
        g[u].append(v)
        g[v].append(u)
    for _, v in fijas:
        entrada[v] += 1
    vistos, pila = {0}, [0]
    while pila:
        for v in g[pila.pop()]:
            if v not in vistos:
                vistos.add(v)
                pila.append(v)
    faltan = [len(g[i])//2-entrada[i] for i in range(n)]
    if len(vistos) != n or any(len(x) % 2 for x in g) or min(faltan) < 0:
        return None
    valor, a = asignar([1]*len(libres), faltan,
                       {(i, v): 1 for i, par in enumerate(libres) for v in par})
    if valor != len(libres):
        return None
    return [(u, v) if (i, v) in a else (v, u) for i, (u, v) in enumerate(libres)]


def _criba(n):
    primo = [False, False]+[True]*(n-1)
    for i in range(2, isqrt(n)+1):
        if primo[i]:
            for j in range(i*i, n+1, i):
                primo[j] = False
    return primo


def zorros(edades):
    n = len(edades)
    primo = _criba(2*max(edades, default=2))
    izq = [i for i, x in enumerate(edades) if x % 2]
    der = [i for i, x in enumerate(edades) if not x % 2]
    if len(izq) != len(der):
        return None
    cupos = {(i, j): 1 for i, u in enumerate(izq) for j, v in enumerate(der)
             if primo[edades[u]+edades[v]]}
    valor, a = asignar([2]*len(izq), [2]*len(der), cupos)
    if valor != n:
        return None
    g = [[] for _ in edades]
    for i, j in a:
        u, v = izq[i], der[j]
        g[u].append(v)
        g[v].append(u)
    mesas, vistos = [], set()
    for v in range(n):
        if v in vistos:
            continue
        mesa = []
        while v not in vistos:
            vistos.add(v)
            mesa.append(v)
            x, y = g[v]
            v = y if x in vistos else x
        mesas.append(mesa)
    return mesas


def operaciones(a, pares):
    r = Red()
    factores = []
    for i, x in enumerate(a):
        f = {}
        p = 2
        while p*p <= x:
            while x % p == 0:
                f[p] = f.get(p, 0)+1
                x //= p
            p += 1
        if x > 1:
            f[x] = 1
        factores.append(f)
        for p, exp in f.items():
            if i % 2:
                r.arco((i, p), 't', exp)
            else:
                r.arco('s', (i, p), exp)
    for i, j in pares:
        if i % 2:
            i, j = j, i
        for p in factores[i].keys() & factores[j].keys():
            r.arco((i, p), (j, p), min(factores[i][p], factores[j][p]))
    return r.aumentar('s', 't')

def clausura(pesos, implica):
    """14. Valor y conjunto cerrado óptimo."""
    r = Red()
    total = sum(max(x, 0) for x in pesos)
    for i, x in enumerate(pesos):
        if x > 0:
            r.arco('s', i, x)
        elif x < 0:
            r.arco(i, 't', -x)
    for i, j in implica:
        r.arco(i, j, total+1)
    valor = total-r.aumentar('s', 't')
    return valor, r.corte('s')-{'s'}


def maquinas(costos, beneficios, requisitos):
    """13. Requisitos (máquina, proyecto)."""
    m = len(costos)
    valor, elegidos = clausura([-x for x in costos]+beneficios,
                                [(m+j, i) for i, j in requisitos])
    return valor, {i for i in elegidos if i < m}, {i-m for i in elegidos if i >= m}


def edificios(topes, normas):
    """15. Normas (izquierda, derecha, altura, multa), extremos incluidos."""
    r = Red()
    total = sum(h*h for h in topes)
    for i, h in enumerate(topes):
        for k in range(1, h+1):
            r.arco('s', (i, k), 2*k-1)
            if k > 1:
                r.arco((i, k), (i, k-1), total+1)
    for j, (a, b, h, multa) in enumerate(normas):
        r.arco(j, 't', multa)
        for i in range(a, b+1):
            if topes[i] > h:
                r.arco((i, h+1), j, total+1)
    valor = total-r.aumentar('s', 't')
    lado = r.corte('s')
    return valor, [sum((i, k) in lado for k in range(1, h+1)) for i, h in enumerate(topes)]


def _cubrir(izq, der, conflictos):
    r = Red()
    grande = sum(izq.values())+1
    for u, x in izq.items():
        r.arco('s', ('i', u), x)
    for v, x in der.items():
        r.arco(('d', v), 't', x)
    for u, v in conflictos:
        r.arco(('i', u), ('d', v), grande)
    valor = r.aumentar('s', 't')
    lado = r.corte('s')
    return valor, {u for u in izq if ('i', u) not in lado}, {v for v in der if ('d', v) in lado}


def cartas(poder, magia, permitidas=None, primo=None):
    if primo is None:
        primo = _criba(2*max(magia, default=1))
    ids = set(range(len(magia))) if permitidas is None else set(permitidas)
    unos = {i for i in ids if magia[i] == 1}
    if unos:
        ids -= unos-{max(unos, key=poder.__getitem__)}
    izq = {i: poder[i] for i in ids if magia[i] % 2}
    der = {i: poder[i] for i in ids if not magia[i] % 2}
    _, a, b = _cubrir(izq, der, ((i, j) for i in izq for j in der if primo[magia[i]+magia[j]]))
    mazo = ids-a-b
    return sum(poder[i] for i in mazo), mazo


def nivel(poder, magia, niveles, k):
    """Niveles no negativos, nivel inicial cero."""
    valores = sorted(set(niveles) | {0})
    primo = _criba(2*max(magia, default=1))
    l, r = 0, len(valores)
    while l < r:
        m = (l+r)//2
        ids = [i for i, x in enumerate(niveles) if x <= valores[m]]
        if cartas(poder, magia, ids, primo)[0] >= k:
            r = m
        else:
            l = m+1
    return valores[l] if l < len(valores) else None


def examen(sanos):
    """Conjunto de coordenadas sanas. Devuelve los asientos elegidos."""
    izq = {p: 1 for p in sanos if p[1] % 2}
    der = {p: 1 for p in sanos if p not in izq}
    conflictos = [((i, j), (x, y)) for i, j in izq for x in (i-1, i, i+1)
                  for y in (j-1, j+1) if (x, y) in der]
    _, a, b = _cubrir(izq, der, conflictos)
    return set(sanos)-a-b


def destruir(salir, entrar, arcos):
    return _cubrir(dict(enumerate(salir)), dict(enumerate(entrar)), arcos)


def grilla(a):
    """19. Puntaje y conjuntos de filas y columnas."""
    r = Red()
    total = sum(max(x, 0) for fila in a for x in fila)
    for i, fila in enumerate(a):
        r.arco(i, 't', sum(max(-x, 0) for x in fila))
        for j, x in enumerate(fila):
            if x < 0:
                r.arco(i, ('c', j), total+1)
            else:
                r.arco(('c', j), i, x)
    for j, col in enumerate(zip(*a)):
        r.arco('s', ('c', j), sum(max(-x, 0) for x in col))
    valor = total-r.aumentar('s', 't')
    lado = r.corte('s')
    return valor, {i for i in range(len(a)) if i in lado}, {
        j for j in range(len(a[0])) if ('c', j) not in lado}
