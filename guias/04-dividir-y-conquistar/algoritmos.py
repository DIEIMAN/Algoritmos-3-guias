"""Práctica 4. Índices Python salvo espejo, rango del merge y hueco del tablero."""
from bisect import bisect_left


def izquierda_dominante(a):
    """4. El tamaño debe ser una potencia de dos."""
    if not a or len(a) & (len(a) - 1):
        raise ValueError("Se requiere una potencia de dos")

    def resolver(l, r):
        if r - l == 1:
            return a[l], True
        m = (l + r) // 2
        x, izq = resolver(l, m)
        y, der = resolver(m, r)
        return x + y, izq and der and x > y

    return resolver(0, len(a))[1]


def espejo(a):
    """5. Posición desde 1 o None, para enteros estrictamente crecientes."""
    l, r = 1, len(a)
    while l <= r:
        m = (l + r) // 2
        if a[m-1] == m:
            return m
        if a[m-1] < m:
            l = m + 1
        else:
            r = m - 1
    return None


def potencia(a, b):
    """6. Exponente entero no negativo."""
    if b < 0:
        raise ValueError("Exponente negativo")
    if b == 0:
        return 1
    mitad = potencia(a, b // 2)
    cuadrado = mitad * mitad
    return cuadrado if b % 2 == 0 else a * cuadrado


def diametro(arbol):
    """7. Árbol vacío: None. Nodo: par (izquierdo, derecho). Mide aristas."""
    def resolver(t):
        if t is None:
            return -1, 0
        hi, di = resolver(t[0])
        hd, dd = resolver(t[1])
        return 1 + max(hi, hd), max(di, dd, hi + hd + 2)

    return resolver(arbol)[1]


def _partir(i, j, k, l):
    """Rectángulo de filas i..j y columnas k..l, extremos inclusivos."""
    if j - i >= l - k:
        m = (i + j) // 2
        return (i, m, k, l), (m+1, j, k, l)
    m = (k + l) // 2
    return (i, j, k, m), (i, j, m+1, l)


def buscar_falso(n, conjuncion):
    """8.1. Recibe el oráculo del enunciado. Devuelve None si no hay falso."""
    rect = (0, n-1, 0, n-1)
    if n == 0 or conjuncion(*rect):
        return None
    while rect[0] != rect[1] or rect[2] != rect[3]:
        a, b = _partir(*rect)
        rect = b if conjuncion(*a) else a
    return rect[0], rect[2]


def contar_falsos(n, conjuncion):
    """8.2. La cota logarítmica supone a lo sumo cinco falsos."""
    def cuenta(i, j, k, l):
        if conjuncion(i, j, k, l):
            return 0
        if i == j and k == l:
            return 1
        a, b = _partir(i, j, k, l)
        return cuenta(*a) + cuenta(*b)

    return cuenta(0, n-1, 0, n-1) if n else 0


def maxima_subsecuencia(a):
    """9. Suma máxima de un segmento contiguo no vacío."""
    if not a:
        raise ValueError("Se requiere al menos un elemento")

    def resolver(l, r):
        if r-l == 1:
            return (a[l],) * 4
        m = (l+r) // 2
        t, p, s, b = resolver(l, m)
        u, q, z, c = resolver(m, r)
        return t+u, max(p, t+q), max(z, u+s), max(b, c, s+q)

    return resolver(0, len(a))[3]


def suma_potencias(a, n):
    """10. Matrices 4 x 4. Devuelve A + ... + A^n, con n potencia de dos."""
    if n < 1 or n & (n-1):
        raise ValueError("Se requiere una potencia de dos")

    def producto(x, y):
        return [[sum(x[i][k]*y[k][j] for k in range(4))
                 for j in range(4)] for i in range(4)]

    def resolver(k):
        if k == 1:
            return a, a
        p, s = resolver(k//2)
        ps = producto(p, s)
        return producto(p, p), [[s[i][j]+ps[i][j] for j in range(4)]
                                for i in range(4)]

    return resolver(n)[1]


def contarInversiones(a):
    """11. Cuenta pares estrictamente invertidos sin modificar a."""
    def resolver(l, r):
        if r-l <= 1:
            return a[l:r], 0
        m = (l+r) // 2
        izq, x = resolver(l, m)
        der, y = resolver(m, r)
        salida = []
        i = j = 0
        total = x+y
        while i < len(izq) and j < len(der):
            if izq[i] <= der[j]:
                salida.append(izq[i])
                i += 1
            else:
                salida.append(der[j])
                total += len(izq)-i
                j += 1
        salida.extend(izq[i:])
        salida.extend(der[j:])
        return salida, total

    return resolver(0, len(a))[1]


def merge_por_rango(a, b, i):
    """12 a-b. Rango i desde 1. Los elementos son todos distintos."""
    if not 1 <= i <= len(a)+len(b):
        raise IndexError(i)
    for x, y in ((a, b), (b, a)):
        l, r = 0, len(x)-1
        while l <= r:
            m = (l+r)//2
            rango = m+1+bisect_left(y, x[m])
            if rango == i:
                return x[m]
            if rango < i:
                l = m+1
            else:
                r = m-1
    raise ValueError("Se requieren valores distintos y ordenados")


def iesimoMerge(a, b, i):
    """12 c. Selección logarítmica por particiones, con rango desde 1."""
    if not 1 <= i <= len(a)+len(b):
        raise IndexError(i)
    l, r = max(0, i-len(b)), min(i, len(a))
    while l <= r:
        x = (l+r)//2
        y = i-x
        if x and y < len(b) and a[x-1] > b[y]:
            r = x-1
        elif y and x < len(a) and b[y-1] > a[x]:
            l = x+1
        elif x == 0:
            return b[y-1]
        elif y == 0:
            return a[x-1]
        else:
            return max(a[x-1], b[y-1])
    raise ValueError("Arreglos sin ordenar")


iésimoMerge = iesimoMerge


def minDif(a, b):
    """13. A creciente y B decreciente, del mismo largo positivo."""
    if not a or len(a) != len(b):
        raise ValueError("Se requieren dos arreglos del mismo largo positivo")
    l, r = 0, len(a)
    while l < r:
        m = (l+r)//2
        if a[m] < b[m]:
            l = m+1
        else:
            r = m
    return min(abs(a[j]-b[j]) for j in (l-1, l) if 0 <= j < len(a))


def ubicar(a, e, aparece):
    """14. Se supone que e existe. aparece(a, i, j, e) incluye ambos extremos."""
    l, r = 0, len(a)-1
    while l < r:
        m = (l+r)//2
        if aparece(a, l, m, e):
            r = m
        else:
            l = m+1
    return l


def encuentroMinimo(x, v):
    """15. Tiempo entero no negativo o None si es imposible."""
    if not x or len(x) != len(v) or min(v) < 0:
        raise ValueError("Datos de posiciones o velocidades inválidos")

    def posible(t):
        izq = max(p-t*s for p, s in zip(x, v))
        der = min(p+t*s for p, s in zip(x, v))
        return izq <= der

    l, r = 0, max(x)-min(x)
    if not posible(r):
        return None
    while l < r:
        m = (l+r)//2
        if posible(m):
            r = m
        else:
            l = m+1
    return l


def tablero(n, i0, j0):
    """16. Las coordenadas de entrada empiezan en 1."""
    if n < 1 or n & (n-1) or not (1 <= i0 <= n and 1 <= j0 <= n):
        raise ValueError("Lado o posición inválidos")
    b = [[0]*n for _ in range(n)]
    siguiente = 1

    def llenar(i, j, lado, hueco):
        nonlocal siguiente
        if lado == 1:
            return
        h = lado//2
        fila, col = hueco
        ocupado = (fila >= i+h, col >= j+h)
        pieza = siguiente
        siguiente += 1
        hijos = []
        for f, c in ((0, 0), (0, 1), (1, 0), (1, 1)):
            if (f, c) == ocupado:
                reservado = hueco
            else:
                reservado = (i+h-1+f, j+h-1+c)
                b[reservado[0]][reservado[1]] = pieza
            hijos.append((i+f*h, j+c*h, h, reservado))
        for hijo in hijos:
            llenar(*hijo)

    llenar(0, 0, n, (i0-1, j0-1))
    return b
