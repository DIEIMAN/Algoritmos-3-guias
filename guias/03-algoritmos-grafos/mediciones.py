"""Ejercicio 2d. Ejecutar con python mediciones.py para regenerar tiempos.csv."""
import csv
from random import Random
from statistics import median
from time import perf_counter_ns

from grafos import triangulo_matriz, triangulo_marcas


def medir():
    azar = Random(314159)
    with open("tiempos.csv", "w", newline="", encoding="utf-8") as salida:
        tabla = csv.writer(salida, lineterminator="\n")
        tabla.writerow(["familia", "n", "m", "muestra", "triangulo",
                        "matriz_us", "marcas_us"])
        for n in (40, 80, 160):
            pares = [(i, j) for i in range(n) for j in range(i+1, n)]
            cruzados = [(i, j) for i, j in pares if i < n//2 <= j]
            for tipo, candidatos, m in [
                ("bipartito", cruzados, 2*n),
                ("bipartito", cruzados, n*n//4),
                ("general", pares, 2*n),
                ("general", pares, n*(n-1)//4),
            ]:
                for k in range(5):
                    aristas = azar.sample(candidatos, m)
                    azar.shuffle(aristas)
                    tiempos = []
                    respuestas = []
                    for algoritmo in (triangulo_matriz, triangulo_marcas):
                        muestras = []
                        for _ in range(3):
                            inicio = perf_counter_ns()
                            resultado = algoritmo(n, aristas)
                            muestras.append((perf_counter_ns()-inicio)/1000)
                        tiempos.append(round(median(muestras), 2))
                        respuestas.append(resultado)
                    assert respuestas[0] == respuestas[1]
                    assert tipo != "bipartito" or not respuestas[0]
                    tabla.writerow([tipo, n, m, k, int(respuestas[0]), *tiempos])


if __name__ == "__main__":
    medir()
