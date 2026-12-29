# Práctica 5 · Backtracking

[Volver al índice](../../ReadME.md) · [Enunciado completo](enunciado.pdf)

Describí qué representa cada llamada y qué decisiones quedan. Probá que las ramas cubren las soluciones y justificá cada poda. Para acotar el tiempo contá nodos y trabajo por nodo.

## Resoluciones y código

[PDF de los 18 ejercicios](soluciones.pdf) · [Fuente LaTeX](soluciones.tex) · [Python](backtracking.py) · [Pruebas](pruebas.py)

| Ejercicios | Funciones en Python |
|---|---|
| 7 a 10 | `subset_sum`, `subconjuntos`, `imprimir` |
| 11 | `magicos` · [Comparación de podas](tiempos.csv) · [Experimento](mediciones.py) |
| 12 a 14 | `maxi_subconjunto`, `coloreo`, `viajante` |
| 15 y 16 | `palabras`, `parejas` |
| 17 y 18 | `costo_abb`, `abb_optimo`, `cadena_adicion` |

En el ejercicio 17, el árbol que el enunciado presenta como óptimo cuesta 33. Para esas mismas frecuencias, el mínimo es **30**. El PDF muestra el árbol y la prueba automatizada compara los 14 ABB posibles.

Desde esta carpeta, con Python 3 y LaTeX con TikZ, ejecutá las pruebas y compilá dos veces para generar los marcadores del PDF.

    python pruebas.py
    pdflatex soluciones.tex
    pdflatex soluciones.tex

Para repetir el experimento del ejercicio 11, ejecutá `python mediciones.py`. Imprime los resultados en formato CSV sin modificar la medición original. Los tiempos varían según el equipo.

## Material de clase

- [correctitud y podas](../../clases/05-backtracking/correctitud-y-podas.pdf)
- [introduccion](../../clases/05-backtracking/introduccion.pdf)
- [practica](../../clases/05-backtracking/practica.pdf)

## Ejercicios

La estrella identifica el mínimo sugerido en el enunciado.

| Nº | Ejercicio | Mínimo |
|---:|---|:---:|
| 1 | Suma Subconjuntos: formalización | ⋆ |
| 2 | MagiCuadrados: formalización | ⋆ |
| 3 | MaxiSubconjunto: formalización | ⋆ |
| 4 | Quiz combinatorio | ⋆ |
| 5 | Suma Subconjuntos: árbol de backtracking | ⋆ |
| 6 | Suma Subconjuntos: recurrencia | ⋆ |
| 7 | Suma Subconjuntos: implementación | ⋆ |
| 8 | Suma Subconjuntos: poda por factibilidad | ⋆ |
| 9 | Suma Subconjuntos: construcción de solución | ⋆ |
| 10 | Suma Subconjuntos: enumeración | ⋆ |
| 11 | MagiCuadrados: backtracking y podas | ⋆ |
| 12 | MaxiSubconjunto: backtracking | ⋆ |
| 13 | Coloreo | ⋆ |
| 14 | Viajante de comercio |  |
| 15 | Palabras en cadena |  |
| 16 | Formando parejas |  |
| 17 | ABB óptimo |  |
| 18 | Cadenas de adición |  |
