##Ejercicio 6 -- Programar de manera recursiva 
# (en su lenguaje favorito) la función del punto anterior. 
# Escribir casos de test para la función, 
# utilizando la fórmula cerrada demostrada en el punto anterior.##

import math

def fibonacci (n):
    if n == 1:
        return 1
    if n == 2:
        return 2
    else:
        return fibonacci(n-1) + fibonacci(n-2)

def binet (n):
    phi = (1 + math.sqrt(5)) / 2
    psi = (1 - math.sqrt(5)) / 2
    return round((1 / math.sqrt(5)) * (phi**(n+1) - psi**(n+1)))

def test_fibonacci():
    for n in range(1, 15):
        assert fibonacci(n) == binet(n), f"Falla en n={n}: fib={fibonacci(n)}, binet={binet(n)}"
    print("Todos los tests pasaron")

test_fibonacci()