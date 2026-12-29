"""Práctica 6. Python 3.9+. Índices desde cero en las estructuras de Python."""
from collections import deque
from functools import cache
from math import inf


def ejercito_td(n):
    """1. Top-down."""
    @cache
    def f(i):
        return 1 if i <= 1 else f(i-1) + f(i-2)
    return f(n)


def ejercito(n):
    a = b = 1
    for _ in range(2, n+1):
        a, b = b, a+b
    return b


def _opciones(dia, ayer):
    # 0 descanso, 1 competencia, 2 gimnasio. El día 3 ofrece ambos.
    yield 0
    for x in (1, 2):
        if dia & x and ayer != x:
            yield x


def vacaciones_td(dias):
    """2. Devuelve (mínimo de descansos, plan)."""
    @cache
    def f(i, ayer):
        if i == len(dias):
            return 0
        return min((x == 0) + f(i+1, x) for x in _opciones(dias[i], ayer))

    valor = f(0, 0)
    plan = []
    ayer = 0
    for i, dia in enumerate(dias):
        for x in _opciones(dia, ayer):
            if (x == 0) + f(i+1, x) == f(i, ayer):
                plan.append(x)
                ayer = x
                break
    return valor, plan


def vacaciones(dias):
    """2. Sólo el valor, con memoria constante."""
    sig = [0]*3
    for dia in reversed(dias):
        sig = [min((x == 0) + sig[x] for x in _opciones(dia, ayer))
               for ayer in range(3)]
    return sig[0]


def subconjuntos(c, k):
    """3. Cada ocurrencia no negativa se usa a lo sumo una vez."""
    dp = [True] + [False]*k
    for x in c:
        for j in range(k, x-1, -1):
            dp[j] = dp[j] or dp[j-x]
    return dp[k]


def caminos_td(adj, s, t):
    """4. Listas de salida de un DAG."""
    pred = [[] for _ in adj]
    for u, vecinos in enumerate(adj):
        for v in vecinos:
            pred[v].append(u)

    @cache
    def f(v):
        return 1 if v == s else sum(f(u) for u in pred[v])
    return f(t)


def caminos(adj, s, t):
    entrada = [0]*len(adj)
    for vecinos in adj:
        for v in vecinos:
            entrada[v] += 1
    cola = deque(v for v, d in enumerate(entrada) if d == 0)
    dp = [0]*len(adj)
    dp[s] = 1
    while cola:
        u = cola.popleft()
        for v in adj[u]:
            dp[v] += dp[u]
            entrada[v] -= 1
            if entrada[v] == 0:
                cola.append(v)
    if any(entrada):
        raise ValueError("El grafo debe ser acíclico")
    return dp[t]


def optipago_prefijo(b, i, j):
    """5c. Pago mínimo de al menos j con los primeros i billetes."""
    if j <= 0:
        return 0, 0
    if i == 0:
        return inf, inf
    x = b[i-1]
    p, q = optipago_prefijo(b, i-1, j-x)
    return min(optipago_prefijo(b, i-1, j), (p+x, q+1))


def optipago_rec(b, costo, memo=True):
    """5d-e. Fija los billetes y memoiza sólo (i, j)."""
    if not memo:
        return optipago_prefijo(b, len(b), costo)

    @cache
    def f(i, j):
        if j <= 0:
            return 0, 0
        if i == 0:
            return inf, inf
        x = b[i-1]
        p, q = f(i-1, max(0, j-x))
        return min(f(i-1, j), (p+x, q+1))

    return f(len(b), costo)


def optipago(b, costo):
    dp = [(0, 0)] + [(inf, inf)]*costo
    for x in b:
        for j in range(costo, 0, -1):
            p, q = dp[max(0, j-x)]
            dp[j] = min(dp[j], (p+x, q+1))
    return dp[costo]


def astro_td(precios):
    """6. Ganancia futura con h asteroides al iniciar el día i."""
    @cache
    def f(i, h):
        if h < 0 or h > len(precios)-i:
            return -inf
        if i == len(precios):
            return 0
        p = precios[i]
        return max(f(i+1, h), f(i+1, h+1)-p, f(i+1, h-1)+p)
    return f(0, 0)


def astro(precios):
    n = len(precios)
    sig = [0] + [-inf]*(n+1)
    for i in range(n-1, -1, -1):
        p = precios[i]
        fila = [-inf]*(n+2)
        for h in range(n-i+1):
            fila[h] = max(sig[h], sig[h+1]-p, sig[h-1]+p if h else -inf)
        sig = fila
    return sig[0]


def cortes(longitud, posiciones):
    """7. Posiciones interiores distintas."""
    x = [0, *sorted(posiciones), longitud]
    n = len(x)
    dp = [[0]*n for _ in range(n)]
    for salto in range(2, n):
        for i in range(n-salto):
            j = i+salto
            dp[i][j] = x[j]-x[i]+min(dp[i][r]+dp[r][j] for r in range(i+1, j))
    return dp[0][-1]


def horizonte(altos, anchos):
    """8. Subsecuencia estrictamente creciente de ancho máximo."""
    rango = {h: i for i, h in enumerate(sorted(set(altos)), 1)}
    bit = [0]*(len(rango)+1)

    def consultar(i):
        valor = 0
        while i:
            valor = max(valor, bit[i])
            i -= i & -i
        return valor

    for h, a in zip(altos, anchos):
        i = rango[h]
        valor = a + consultar(i-1)
        while i < len(bit):
            bit[i] = max(bit[i], valor)
            i += i & -i
    return consultar(len(rango))


def vida(a):
    """9. Grilla no vacía. Transposición lógica sin copiar."""
    m, n = len(a), len(a[0])
    filas, cols = max(m, n), min(m, n)
    dp = [inf]*(cols+1)
    dp[cols-1] = 1
    for i in range(filas-1, -1, -1):
        for j in range(cols-1, -1, -1):
            x = a[i][j] if m >= n else a[j][i]
            dp[j] = max(1, min(dp[j], dp[j+1])-x)
    return dp[0]


def cajas(pesos, soportes):
    """10. Se agrega la caja actual debajo de una pila ya construida."""
    n = len(pesos)
    dp = [0] + [inf]*n
    for i in range(n-1, -1, -1):
        for k in range(n-i, 0, -1):
            if dp[k-1] <= soportes[i]:
                dp[k] = min(dp[k], pesos[i]+dp[k-1])
    return max(k for k in range(n+1) if dp[k] < inf)


def _potencia(a, b, tope):
    resultado = 1
    while b:
        if b % 2:
            resultado = min(tope, resultado*a)
        a = min(tope, a*a)
        b //= 2
    return resultado


def operaciones(v, w):
    """11. Devuelve una lista de símbolos o None. Convención 0**0 = 1."""
    tope = w+1
    origen = min(tope, v[0])
    capas = [{origen: None}]
    for b in v[1:]:
        nueva = {}
        for a in capas[-1]:
            for op, valor in (("+", a+b), ("*", a*b), ("^", _potencia(a, b, tope))):
                nueva.setdefault(min(tope, valor), (a, op))
        capas.append(nueva)
    if w not in capas[-1]:
        return None
    ops = []
    for i in range(len(v)-1, 0, -1):
        w, op = capas[i][w]
        ops.append(op)
    return ops[::-1]


def dados(n, s, k, distinguibles=True):
    """12. Cada dado tiene caras 1 a k."""
    @cache
    def f(i, j):
        if i == 0:
            return int(j == 0)
        if j < i or j > i*k:
            return 0
        return sum(f(i-1, j-x) for x in range(1, min(j, k)+1))

    @cache
    def g(i, j, h):
        if i == 0:
            return int(j == 0)
        if h == 0 or j < i or j > i*h:
            return 0
        return g(i, j, h-1) + (g(i-1, j-h, h) if j >= h else 0)

    return f(n, s) if distinguibles else g(n, s, k)


def legiones(p, d, mp, md):
    """13. Ventanas deslizantes sobre filas y columnas."""
    if p == d == 0:
        return 1
    a = [[0]*(d+1) for _ in range(p+1)]
    b = [[0]*(d+1) for _ in range(p+1)]
    a[0][0] = b[0][0] = 1
    for i in range(p+1):
        for j in range(d+1):
            if i:
                a[i][j] = (a[i-1][j] if i+j > 1 else 0) + b[i-1][j]
                if i > mp:
                    a[i][j] -= b[i-mp-1][j]
            if j:
                b[i][j] = (b[i][j-1] if i+j > 1 else 0) + a[i][j-1]
                if j > md:
                    b[i][j] -= a[i][j-md-1]
    return a[p][d]+b[p][d]


def granjero(a, k):
    """14. Fila 0 inicial. Devuelve (máximo, columnas desde 0) o None."""
    m, q = len(a[0]), k+1
    prev = [[-inf]*q for _ in range(m)]
    for x, valor in enumerate(a[0]):
        prev[x][valor % q] = valor
    padres = []
    for fila in a[1:]:
        actual = [[-inf]*q for _ in range(m)]
        padre = [[None]*q for _ in range(m)]
        for x, valor in enumerate(fila):
            for u in (x-1, x+1):
                if 0 <= u < m:
                    for r, total in enumerate(prev[u]):
                        nuevo = (r+valor) % q
                        if total+valor > actual[x][nuevo]:
                            actual[x][nuevo] = total+valor
                            padre[x][nuevo] = u, r
        padres.append(padre)
        prev = actual
    total, x = max((prev[x][0], x) for x in range(m))
    if total == -inf:
        return None
    camino = [x]
    r = 0
    for padre in reversed(padres):
        x, r = padre[x][r]
        camino.append(x)
    return total, camino[::-1]
