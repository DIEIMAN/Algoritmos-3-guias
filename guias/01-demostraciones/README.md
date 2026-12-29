# Práctica 1 · Demostraciones

[Volver al índice](../../ReadME.md) · [Enunciado completo](enunciado.pdf) · [Campus](https://campus.exactas.uba.ar/mod/resource/view.php?id=131384) · [Clases de la materia](https://campus.exactas.uba.ar/course/view.php?id=1307&section=6)

Para una prueba por inducción, escribí la proposición con su dominio, verificá los casos base, explicitá la hipótesis inductiva e indicá dónde la usás en el paso.

Los ejercicios 12 a 15 retoman los temas de los primeros cuatro del [repaso anterior](../../archivo/00-repaso/guia0.pdf). Para los ejercicios 16 y 17, la guía de 2026 trabaja con el triángulo de Pascal.

## Resoluciones

[PDF con los 20 ejercicios](soluciones.pdf) · [Fuente LaTeX](soluciones.tex) · [Ejercicio 17 en Python](pascal.py)

El PDF tiene un marcador por ejercicio. Las soluciones 8, 9, 10 y 12 a 15 adaptan las del repaso anterior.

Para compilar desde esta carpeta, mantené `pascal.py` junto a `soluciones.tex`. La segunda pasada genera los marcadores.

    pdflatex soluciones.tex
    pdflatex soluciones.tex

Para comprobar las 441 celdas del ejercicio 17, ejecutá `python pascal.py` con Python 3.8 o posterior.

## Ejercicios

La estrella identifica el mínimo sugerido en el enunciado.

| Nº | Tema | Mínimo |
|---:|---|:---:|
| 1 | Predicados y fórmulas |  |
| 2 | Cuadrado de un impar |  |
| 3 | Producto de un par y un impar |  |
| 4 | Contraejemplo |  |
| 5 | Suma de enteros consecutivos |  |
| 6 | Paridad del cubo |  |
| 7 | Pelotas de tenis y cajas |  |
| 8 | Suma de los primeros naturales |  |
| 9 | Error de inducción en potencias | ⋆ |
| 10 | Detección de un error de demostración | ⋆ |
| 11 | Corrección de una demostración | ⋆ |
| 12 | Suma de impares |  |
| 13 | Suma de potencias de dos |  |
| 14 | Colonia de hormigas |  |
| 15 | Crecimiento exponencial y cuadrático |  |
| 16 | Triángulo de Pascal | ⋆ |
| 17 | Implementación recursiva y pruebas | ⋆ |
| 18 | Cambio de fase | ⋆ |
| 19 | Principio del palomar | ⋆ |
| 20 | Complejidad asintótica |  |
