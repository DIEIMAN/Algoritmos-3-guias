"""
C. Viaje
time limit per test3 s.
memory limit per test256 MB
Recientemente Irina llegó a una de las ciudades más famosas de Berland — la ciudad de Berlatov. En la ciudad hay n
 lugares turísticos, numerados de 1
 a n
, y algunos de ellos están conectados por calles de un solo sentido. Las calles de Berlatov están diseñadas de manera que no hay recorridos cíclicos entre los lugares turísticos.

Inicialmente Irina está en el lugar turístico 1
, y el destino final de su viaje es el lugar turístico n
. Naturalmente, Irina quiere visitar la mayor cantidad posible de lugares turísticos durante su viaje. Sin embargo, la estadía de Irina en Berlatov es limitada y no puede quedarse más de T
 unidades de tiempo.

Ayudá a Irina a determinar cuántos lugares turísticos puede visitar durante su viaje desde el lugar turístico 1
 hasta el lugar turístico n
 en un tiempo que no supere T
. Se garantiza que existe al menos un recorrido desde el lugar turístico 1
 hasta el lugar turístico n
 que Irina puede completar en no más de T
 unidades de tiempo.

Input
La primera línea de la entrada contiene tres enteros n,m
 y T
 (2≤n≤5000,1≤m≤5000,1≤T≤109
) — la cantidad de lugares turísticos, la cantidad de calles entre ellos y el tiempo de estadía de Irina en Berlatov, respectivamente.

Las siguientes m
 líneas describen las calles de Berlatov. La i
-ésima de ellas contiene 3
 enteros ui,vi,ti
 (1≤ui,vi≤n,ui≠vi,1≤ti≤109
), lo que significa que hay una calle que parte del lugar turístico ui
 y lleva al lugar turístico vi
, e Irina tarda ti
 unidades de tiempo en recorrerla. Se garantiza que las calles no forman recorridos cíclicos.

Se garantiza que hay a lo sumo una calle entre cada par de lugares turísticos.

Output
Imprimir en la primera línea un único entero k
 (2≤k≤n
) — la cantidad máxima de lugares turísticos que Irina puede visitar durante su viaje desde el lugar turístico 1
 hasta el lugar turístico n
 en un tiempo que no supere T
.

Imprimir en la segunda línea k
 enteros distintos — los índices de los lugares turísticos que Irina visitará en su recorrido, en el orden en que los encuentra.

Si hay varias respuestas, imprimir cualquiera de ellas.

Examples
InputCopy
4 3 13
1 2 5
2 3 7
2 4 8
OutputCopy
3
1 2 4 
InputCopy
6 6 7
1 2 2
1 3 3
3 6 3
2 4 2
4 6 2
6 5 1
OutputCopy
4
1 2 4 6 
InputCopy
5 5 6
1 3 3
3 5 3
1 2 2
2 4 3
4 5 2
OutputCopy
3
1 3 5 
"""

from array import array

def recibir_entrada():
    entrada = input().split()
    n = int(entrada[0])
    m = int(entrada[1])
    t = int(entrada[2])
    
    grafo = [[] for _ in range(n + 1)]
    for i in range(m):
        entrada = input().split()
        u = int(entrada[0])
        v = int(entrada[1])
        tiempo = int(entrada[2])
        grafo[u].append((v, tiempo))

        
    
    
    
    return n, m, t, grafo



def viaje(n,m,t,grafo):
    memoria = [array('I', [t+1]) * (n+1) for i in range(n+1)]
    
    camino = [array('H', [0]) * (n+1) for i in range(n+1)]

    memoria[1][1]=0    
   
    for k in range (1,n):
         for ciudad in range (1,n+1):
            if memoria[k][ciudad] != (t+1):
              
              
              for siguiente,distancia in grafo[ciudad]:
                   
                   nuevoTiempo=memoria[k][ciudad] + distancia

                   if nuevoTiempo <memoria[k+1][siguiente]:
                        memoria[k+1][siguiente]=nuevoTiempo
                        camino[k+1][siguiente]=ciudad 

    mejorCantidad=0
    for k in range(2,n+1):
        if memoria[k][n]<=t:
            mejorCantidad=k

    k=mejorCantidad
    ciudad=n
    recorrido =[]
    while k>1:
         recorrido.append(ciudad)
         ciudad=camino[k][ciudad]
         k-=1
    recorrido.append(1)
    recorrido.reverse()
    
    return mejorCantidad,recorrido



n, m, t, grafo = recibir_entrada()

cantidad, recorrido = viaje(n, m, t, grafo)

print(cantidad)
print(*recorrido)
