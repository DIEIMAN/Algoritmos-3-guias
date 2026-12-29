# Práctica 9 · Flujo en redes

[Volver al índice](../../ReadME.md) · [Enunciado completo](enunciado.pdf)

Definí fuente, sumidero y capacidades. Probá cómo pasar de una solución a un flujo y viceversa. Justificá conservación, integralidad cuando corresponda y el vínculo entre valor del flujo y objetivo.

## Resoluciones

[PDF de los 19 ejercicios](soluciones.pdf) · [Fuente LaTeX](soluciones.tex) · [Modelos en Python](flujo.py) · [Pruebas](pruebas.py)

Cada ejercicio ocupa la página de su número. La clase `Red` implementa Edmonds–Karp y recupera el lado de la fuente en el corte mínimo. Las funciones usan índices desde cero.

Para correr las pruebas con Python 3.8 o posterior y recompilar el PDF con sus marcadores, ejecutá desde esta carpeta

```sh
python pruebas.py
pdflatex soluciones.tex
pdflatex soluciones.tex
```

## Material de clase

- [ejercicios](../../clases/09-flujo/ejercicios.pdf)
- [practica](../../clases/09-flujo/practica.pdf)
- [teoria](../../clases/09-flujo/teoria.pdf)

## Ejercicios

La estrella identifica el mínimo sugerido en el enunciado.

| Nº | Ejercicio | Mínimo |
|---:|---|:---:|
| 1 | Capacidades y flujos | ⋆ |
| 2 | Corte mínimo | ⋆ |
| 3 | Caminos disjuntos | ⋆ |
| 4 | Popular | ⋆ |
| 5 | Matching máximo | ⋆ |
| 6 | Casamiento | ⋆ |
| 7 | Sumas en matriz |  |
| 8 | Hospital | ⋆ |
| 9 | Realización de digrafos |  |
| 10 | Eulerizando |  |
| 11 | Cena de zorros |  |
| 12 | Arreglo y operaciones |  |
| 13 | Máquinas y tareas |  |
| 14 | Sufijo de suma máxima | ⋆ |
| 15 | Edificios y restricciones |  |
| 16 | Juego de cartas |  |
| 17 | Alumnos en el examen |  |
| 18 | Destruyendo el grafo |  |
| 19 | Cartas en la grilla (difícil) |  |
