# Práctica 3 · Algoritmos sobre grafos

[Volver al índice](../../ReadME.md) · [Enunciado completo](enunciado.pdf)

Indicá cómo representás el grafo y qué información guardás al visitar cada vértice. Justificá por qué el recorrido encuentra lo pedido y contabilizá el espacio auxiliar.

## Resoluciones y código

[PDF con los 18 ejercicios](soluciones.pdf) · [Fuente LaTeX](soluciones.tex)

- [Algoritmos en Python](grafos.py) para triángulos (2), bipartición o ciclo impar (10), componentes (15) y ciclo mínimo de longitud par (17 e).
- [Experimento de triángulos](mediciones.py) y [mediciones en microsegundos](tiempos.csv). La tabla del PDF resume la corrida original. Los tiempos dependen de la máquina.
- [Pruebas exhaustivas](pruebas.py) sobre los 33.868 grafos simples etiquetados de hasta seis vértices. El ejercicio 17 se prueba en los 2.513 que tienen ciclo mínimo par.

Desde esta carpeta, con Python 3 y su biblioteca estándar, ejecutá los ejemplos y las pruebas.

    python grafos.py
    python pruebas.py

Para repetir el experimento, ejecutá `python mediciones.py`. Esto reemplaza `tiempos.csv`. Para generar el PDF con sus marcadores, ejecutá dos veces `pdflatex soluciones.tex` con TikZ instalado.

## Material de clase

- [practica](../../clases/03-algoritmos-grafos/practica.pdf)
- [teoria](../../clases/03-algoritmos-grafos/teoria.pdf)

## Ejercicios

La estrella identifica el mínimo sugerido en el enunciado.

| Nº | Ejercicio | Mínimo |
|---:|---|:---:|
| 1 | Representación de grafos | ⋆ |
| 2 | Triángulos | ⋆ |
| 3 | Orden topológico | ⋆ |
| 4 | Ciclos rho | ⋆ |
| 5 | Gemelos y mellizos |  |
| 6 | Grafos threshold – Caracterización |  |
| 7 | Grafos threshold – Algoritmo |  |
| 8 | Aristas únicas |  |
| 9 | GeoCuadrados |  |
| 10 | Grafos bipartitos | ⋆ |
| 11 | Puentes vs. puntos de corte |  |
| 12 | Puentes | ⋆ |
| 13 | Orientaciones fuertes | ⋆ |
| 14 | Orientación de calles |  |
| 15 | Componentes conexas | ⋆ |
| 16 | Árboles geodésicos | ⋆ |
| 17 | Ciclo mínimo par |  |
| 18 | Árbol geodésico de peso mínimo |  |
