# Práctica 4 · Dividir y conquistar

[Volver al índice](../../ReadME.md) · [Enunciado completo](enunciado.pdf)

Definí el caso base, los tamaños de los subproblemas y cómo combinás las respuestas. Probá correctitud por inducción y resolvé la recurrencia de tiempo, incluyendo el costo de combinar.

## Resoluciones y código

[PDF con los 16 ejercicios](soluciones.pdf) · [Fuente LaTeX](soluciones.tex) · [Algoritmos en Python](algoritmos.py) · [Pruebas](pruebas.py)

Los ejercicios 1 a 3 analizan el código y las recurrencias del enunciado. Las implementaciones cubren los ejercicios 4 a 16, incluidas ambas variantes de Merge selectivo. Los rangos del merge, las posiciones de Índice espejo y las coordenadas de entrada de L-Tetris empiezan en 1. Los demás índices empiezan en 0.

En el 8 y el 14 se pasan las consultas del enunciado como funciones. Las pruebas simulan esas consultas para verificar el resultado. Los tiempos de la guía suponen los costos de los oráculos dados.

Desde esta carpeta, con Python 3 y LaTeX con TikZ, ejecutá los siguientes comandos. La segunda compilación completa los marcadores del PDF.

    python pruebas.py
    pdflatex soluciones.tex
    pdflatex soluciones.tex

## Material de clase

- [practica](../../clases/04-dividir-y-conquistar/practica.pdf)
- [teoria](../../clases/04-dividir-y-conquistar/teoria.pdf)

## Ejercicios

La estrella identifica el mínimo sugerido en el enunciado.

| Nº | Ejercicio | Mínimo |
|---:|---|:---:|
| 1 | MergeSort | ⋆ |
| 2 | Búsqueda binaria | ⋆ |
| 3 | Complexity quest | ⋆ |
| 4 | Izquierda dominante | ⋆ |
| 5 | Índice espejo | ⋆ |
| 6 | Potencia logarítmica | ⋆ |
| 7 | Distancia máxima | ⋆ |
| 8 | Cazador de falsos | ⋆ |
| 9 | Máxima subsecuencia |  |
| 10 | Suma de potencias |  |
| 11 | Contar inversiones |  |
| 12 | Merge selectivo |  |
| 13 | Diferencia mínima |  |
| 14 | SubBúsqueda |  |
| 15 | Encuentro mínimo 1 |  |
| 16 | L-Tetris |  |
