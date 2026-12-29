# Práctica 8 · Camino mínimo

[Volver al índice](../../ReadME.md) · [Enunciado completo](enunciado.pdf)

Detallá vértices, aristas, pesos y origen. Verificá las precondiciones del algoritmo y explicá cómo recuperar la respuesta. Incluí el costo de construir el grafo y traducir el resultado.

## Resoluciones

[PDF de los 20 ejercicios](soluciones.pdf) · [Fuente LaTeX](soluciones.tex) · [Fantasmagórico](01-fantasmagorico.py) · [Código de apoyo para los ejercicios 2 a 20](caminos.py) · [Pruebas](pruebas.py)

Cada ejercicio ocupa la página de su número. En los ejercicios 5 y 9 se distingue entre caminos simples y recorridos mínimos cuando hay ciclos de peso cero. En el 9, `eficiencia` devuelve los conteos por arista y admite `simples=True` para la versión por enumeración.

Para correr las pruebas y recompilar el PDF con marcadores, ejecutá desde esta carpeta

```sh
python pruebas.py
pdflatex soluciones.tex
pdflatex soluciones.tex
```

## Material de clase

- [luna y mao mao](../../clases/08-camino-minimo/luna-y-mao-mao.pdf)
- [pizarron](../../clases/08-camino-minimo/pizarron.pdf)
- [practica](../../clases/08-camino-minimo/practica.pdf)
- [teoria](../../clases/08-camino-minimo/teoria.pdf)

## Ejercicios

La estrella identifica el mínimo sugerido en el enunciado.

| Nº | Ejercicio | Mínimo |
|---:|---|:---:|
| 1 | Fantasmagórico | ⋆ |
| 2 | Grilla modular | ⋆ |
| 3 | Camino mínimo/máximo en DAGs | ⋆ |
| 4 | Peaje | ⋆ |
| 5 | st-eficiencia | ⋆ |
| 6 | Recorridos acotados | ⋆ |
| 7 | Recorrido cuasi positivo | ⋆ |
| 8 | Aristas críticas | ⋆ |
| 9 | Máximamente st-eficiente | ⋆ |
| 10 | Puntajes | ⋆ |
| 11 | Depósitos | ⋆ |
| 12 | Comidas | ⋆ |
| 13 | Camino mixto |  |
| 14 | Conjuntos geodésicos |  |
| 15 | Gestión de proyectos |  |
| 16 | Recorridos de longitud par |  |
| 17 | Aristas superadoras |  |
| 18 | Peso multiplicativo mínimo |  |
| 19 | Múltiplo especial |  |
| 20 | Problema del vuelto |  |
