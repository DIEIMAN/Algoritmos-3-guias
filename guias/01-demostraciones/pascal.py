from functools import lru_cache
from math import comb


@lru_cache(maxsize=None)
def celda(f, c):
    """Valor de la celda de fila f y columna c, enteros no negativos."""
    if f < 0 or c < 0:
        raise ValueError("Los indices deben ser no negativos")
    if f == 0 or c == 0:
        return 1
    return celda(f - 1, c) + celda(f, c - 1)


if __name__ == "__main__":
    for f in range(21):
        for c in range(21):
            assert celda(f, c) == comb(f + c, f), (f, c)
    print("441 casos correctos")
