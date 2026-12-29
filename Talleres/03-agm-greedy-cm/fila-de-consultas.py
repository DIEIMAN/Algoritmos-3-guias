"""
A. Fila de Consultas
time limit per test1 s.
memory limit per test256 MB
Es semana de entrega del TP de Algoritmos y Estructuras de Datos III, y la fila para consultas está llena. Feli, una de las ayudantes, quiere que la menor cantidad posible de alumnos se vaya frustrada.

Hay n
 alumnos esperando para consultar. Para cada uno se sabe cuánto tiempo ti
 va a tardar su consulta. Un alumno se frustra si el tiempo que espera es mayor que el tiempo que dura su propia consulta: nadie quiere esperar una hora para preguntar algo de dos minutos. El tiempo que espera un alumno es la suma de las duraciones de las consultas de todos los que están delante suyo en la fila.

Feli puede reordenar la fila como quiera. Ayudala a calcular cuál es la máxima cantidad de alumnos no frustrados que se puede lograr.

Input
La primera línea contiene un entero n
 (1≤n≤105
).

La segunda línea contiene n
 enteros ti
 (1≤ti≤109
), separados por espacios: la duración de la consulta de cada alumno.

Output
Imprimí un único número: la máxima cantidad de alumnos no frustrados.

Examples
InputCopy
5
15 2 1 5 3
OutputCopy
4
Note
El valor 4
 se logra, por ejemplo, con el orden 1,2,3,5,15
. Así, todos quedan conformes excepto el alumno cuya consulta dura 5.



"""

def recibir_entrada():
    n= int(input())
    tiempos= [int(t) for t in input().split()]

    return n,tiempos

def consultas(n,tiempos):
    tiempos =sorted(tiempos)
    esperaAcumulada=0
    frustrados =0
    conformes =0
    for t in range( n):

        if esperaAcumulada > tiempos[t]:
            frustrados+=1
        else:
            conformes +=1
            esperaAcumulada+=tiempos[t]
    return conformes
n,tiempos= recibir_entrada()

print(consultas(n,tiempos))