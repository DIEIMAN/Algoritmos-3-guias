"""Práctica 5. Implementaciones sin memoización. Los índices internos empiezan en 0."""


def subset_sum(c, k, poda=False):
    """7 y 8. Decisión para valores no negativos."""
    def f(i, j):
        if poda and j < 0:
            return False
        if i == 0:
            return j == 0
        return f(i-1, j) or f(i-1, j-c[i-1])
    return f(len(c), k)


def subconjuntos(c, k):
    """9 y 10. Genera tuplas de índices desde 1, distinguiendo ocurrencias."""
    elegidos = []

    def f(i, j):
        if j < 0:
            return
        if i == 0:
            if j == 0:
                yield tuple(reversed(elegidos))
            return
        yield from f(i-1, j)
        elegidos.append(i)
        yield from f(i-1, j-c[i-1])
        elegidos.pop()

    return f(len(c), k)


def imprimir(c, k, todos=False):
    encontrado = False
    for indices in subconjuntos(c, k):
        encontrado = True
        print([c[i-1] for i in indices])
        if not todos:
            return True
    return encontrado


def magicos(n, modo="formula"):
    """11. Devuelve (cuadrados, llamadas). Cuenta rotaciones y reflejos."""
    if n < 1 or modo not in ("sin", "fila", "formula"):
        raise ValueError("Orden o modo inválido")
    m = n*n
    libres = list(range(1, m+1))
    sumas = [0]*(2*n+2)
    faltan = [n]*len(sumas)
    objetivo = n*(m+1)//2
    llamadas = 0
    lineas = []
    for i in range(n):
        for j in range(n):
            ids = [i, n+j]
            if i == j:
                ids.append(2*n)
            if i+j == n-1:
                ids.append(2*n+1)
            lineas.append(ids)

    def f(p):
        nonlocal llamadas
        llamadas += 1
        if p == m:
            return int(all(s == sumas[0] for s in sumas))
        total = 0
        for q in range(p, m):
            libres[p], libres[q] = libres[q], libres[p]
            x = libres[p]
            for t in lineas[p]:
                sumas[t] += x
                faltan[t] -= 1
            seguir = True
            if modo == "fila" and p+1 >= n:
                # La primera fila ya fija la suma común.
                seguir = all(sumas[t] <= sumas[0] for t in lineas[p] if t < 2*n)
            elif modo == "formula":
                # Cada casilla pendiente aportará entre 1 y m.
                seguir = all(sumas[t]+faltan[t] <= objetivo <= sumas[t]+m*faltan[t]
                             for t in lineas[p])
            if seguir:
                total += f(p+1)
            for t in lineas[p]:
                sumas[t] -= x
                faltan[t] += 1
            libres[p], libres[q] = libres[q], libres[p]
        return total

    return f(0), llamadas


def maxi_subconjunto(m, k, minimizar=False):
    """12. Matriz simétrica no negativa. Devuelve valor e índices desde 1."""
    n = len(m)
    if not 0 <= k <= n:
        raise ValueError("Cardinalidad inválida")
    tope = max((max(fila) for fila in m), default=0)
    actual = []
    mejor = None
    testigo = None

    def f(i, valor):
        nonlocal mejor, testigo
        s = len(actual)
        if s > k or s+n-i < k:
            return
        if mejor is not None:
            if minimizar and valor >= mejor:
                return
            if not minimizar and valor+(k*k-s*s)*tope <= mejor:
                return
        if s == k:
            mejor = valor
            testigo = [j+1 for j in actual]
            return
        aporte = m[i][i] + 2*sum(m[i][j] for j in actual)
        actual.append(i)
        f(i+1, valor+aporte)
        actual.pop()
        f(i+1, valor)

    f(0, 0)
    return mejor, testigo


def coloreo(adj, k):
    """13. Listas simétricas de un grafo simple. None si es imposible."""
    colores = [-1]*len(adj)

    def f(i):
        if i == len(adj):
            return True
        for c in range(k):
            if all(colores[v] != c for v in adj[i]):
                colores[i] = c
                if f(i+1):
                    return True
                colores[i] = -1
        return False

    return colores if f(0) else None


def viajante(w):
    """14. Devuelve costo y permutación desde 1. Admite costos asimétricos."""
    n = len(w)
    if not n:
        return 0, []
    camino = [0]
    libres = list(range(1, n))
    mejor, ruta = float("inf"), None

    def f(p, costo):
        nonlocal mejor, ruta
        if costo >= mejor:
            return
        if p == len(libres):
            total = costo + w[camino[-1]][0]
            if total < mejor:
                mejor, ruta = total, [i+1 for i in camino]
            return
        for q in range(p, len(libres)):
            libres[p], libres[q] = libres[q], libres[p]
            camino.append(libres[p])
            f(p+1, costo+w[camino[-2]][camino[-1]])
            camino.pop()
            libres[p], libres[q] = libres[q], libres[p]

    f(0, 0)
    return mejor, ruta


def palabras(s, palabra):
    """15. palabra recibe una cadena y devuelve un booleano."""
    def f(i):
        if i == len(s):
            return True
        for j in range(i+1, len(s)+1):
            if palabra(s[i:j]) and f(j):
                return True
        return False
    return f(0)


def parejas(adj):
    """16. Decide matching perfecto en un grafo simple no dirigido."""
    n = len(adj)
    libre = [True]*n

    def f(r):
        if r == 0:
            return True
        for u in range(n):
            if libre[u] and not any(libre[v] for v in adj[u]):
                return False
        u = libre.index(True)
        libre[u] = False
        for v in adj[u]:
            if libre[v]:
                libre[v] = False
                if f(r-2):
                    return True
                libre[v] = True
        libre[u] = True
        return False

    return n % 2 == 0 and f(n)


def costo_abb(arbol, frec, nivel=1):
    """17a. Árbol vacío None o (clave desde 1, izquierdo, derecho)."""
    if arbol is None:
        return 0
    r, izq, der = arbol
    return (nivel*frec[r-1] + costo_abb(izq, frec, nivel+1)
            + costo_abb(der, frec, nivel+1))


def abb_optimo(frec):
    """17b. Costo mínimo y árbol, sin guardar resultados de subproblemas."""
    pref = [0]
    for x in frec:
        pref.append(pref[-1]+x)

    def f(i, j):
        if i == j:
            return 0, None
        mejor, arbol = float("inf"), None
        for r in range(i, j):
            a, izq = f(i, r)
            b, der = f(r+1, j)
            costo = pref[j]-pref[i]+a+b
            if costo < mejor:
                mejor, arbol = costo, (r+1, izq, der)
        return mejor, arbol

    return f(0, len(frec))


def cadena_adicion(n):
    """18. Cadena óptima para n positivo. La longitud incluye el 1."""
    if n < 1:
        raise ValueError("El objetivo debe ser positivo")
    mejor = list(range(1, n+1))
    actual = [1]

    def f():
        nonlocal mejor
        x = actual[-1]
        if x == n:
            if len(actual) < len(mejor):
                mejor = actual.copy()
            return
        # Con un término menos que la mejor cadena, aun duplicando en cada paso.
        pasos = len(mejor)-1-len(actual)
        if pasos <= 0 or x << pasos < n:
            return
        siguientes = {a+b for a in actual for b in actual if x < a+b <= n}
        for y in sorted(siguientes, reverse=True):
            actual.append(y)
            f()
            actual.pop()

    f()
    return mejor
