"""Ejercicio 11. Ejecutar desde esta carpeta con python mediciones.py."""
from statistics import median
from time import perf_counter
from backtracking import magicos

if __name__ == "__main__":
    print("n,modo,cuadrados,llamadas,mediana_ms")
    for n in range(1, 4):
        for modo in ("sin", "fila", "formula"):
            tiempos = []
            for _ in range(5):
                inicio = perf_counter()
                cantidad, llamadas = magicos(n, modo)
                tiempos.append((perf_counter()-inicio)*1000)
                assert cantidad == (1, 0, 8)[n-1]
            print(n, modo, cantidad, llamadas, round(median(tiempos), 4), sep=",")
