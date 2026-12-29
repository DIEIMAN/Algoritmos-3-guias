"""
C. Conexión de Computadoras
time limit per test2 s.
memory limit per test256 MB
Se viene el parcial de Algoritmos y Estructuras de Datos III y Rafa, uno de las ayudantes, tiene que dejar listo el laboratorio: todas las computadoras tienen que tener internet.

Hay n
 computadoras en el laboratorio, numeradas de 1
 a n
. La computadora i
 está ubicada xi
 metros al norte de la puerta y yi
 metros al este de la puerta. Es posible que (xi,yi)=(xj,yj)
 incluso si i≠j
 (por ejemplo, dos notebooks apoyadas en el mismo banco).

Rafa tiene que darle internet a cada computadora, ya sea instalándole un router propio, o conectándola con un cable a otra computadora que ya tenga internet. Así, una computadora tiene internet si tiene un router propio o si está conectada a una computadora con internet, ya sea directamente o a través de una cadena de conexiones.

Instalar un router en la computadora i
 cuesta ci
 pesos;
Conectar la computadora i
 con la computadora j
 cuesta ki+kj
 pesos por metro de cable usado en la conexión. Sin embargo, los cables van por los pasillos, así que solo pueden ir en las direcciones cardinales (Norte, Sur, Este, Oeste). Los cables se pueden cruzar entre sí. Cada cable tiene que tener sus dos extremos en alguna computadora. Si la computadora i
 y la computadora j
 se conectan con un cable, el cable sigue algún camino más corto de la computadora i
 a la computadora j
. Por lo tanto, la longitud del cable si se conectan la computadora i
 y la computadora j
 es |xi−xj|+|yi−yj|
 metros.
Rafa quiere gastar lo menos posible, porque el presupuesto del departamento es prácticamente 0. Pero está tapado corrigiendo parciales y no tiene tiempo de pensarlo, así que te pide ayuda.

Tenés que darle a Rafa la siguiente información: la mínima cantidad de pesos necesaria para que todas las computadoras tengan internet, las computadoras en las que se van a instalar routers y las conexiones que hay que hacer.

Si hay varias formas de elegir las computadoras y las conexiones que logran el costo mínimo, imprimí cualquiera.

Input
La primera línea de la entrada contiene un único entero n
 (1≤n≤2000
), que es la cantidad de computadoras.

Luego siguen n
 líneas. La i
-ésima línea contiene dos enteros separados por espacios xi
 (1≤xi≤106
) y yi
 (1≤yi≤106
), que son las coordenadas de la i
-ésima computadora.

La siguiente línea contiene n
 enteros separados por espacios c1,c2,…,cn
 (1≤ci≤109
), que es el costo de instalar un router en la i
-ésima computadora.

La última línea contiene n
 enteros separados por espacios k1,k2,…,kn
 (1≤ki≤109
).

Output
En la primera línea imprimí un único entero, la mínima cantidad de pesos necesaria.

Luego, imprimí un entero v
 — la cantidad de routers a instalar.

A continuación, imprimí v
 enteros separados por espacios, los índices de las computadoras en las que se va a instalar un router. Cada número debe estar entre 1
 y n
 y todos los números deben ser distintos entre sí. Podés imprimirlos en cualquier orden.

Después, imprimí un entero e
 — la cantidad de conexiones a realizar.

Finalmente, imprimí e
 pares de enteros a
 y b
 (1≤a,b≤n
, a≠b
), que indican que se va a conectar la computadora a
 con la computadora b
. Cada par no ordenado de computadoras debe aparecer como mucho una vez (para cada (a,b)
 no debe haber otro par (a,b)
 ni (b,a)
). Podés imprimir los pares en cualquier orden.

Si hay varias formas de elegir las computadoras y las conexiones que logran el costo mínimo, imprimí cualquiera.

Examples
InputCopy
3
2 3
1 1
3 2
3 2 3
3 2 3
OutputCopy
8
3
1 2 3 
0
InputCopy
3
2 1
1 2
3 3
23 2 23
3 2 3
OutputCopy
27
1
2 
2
1 2
2 3


"""
def recibir_entrada():
    n= int(input())
    
    coordenadas= []
    for i in range(n):
        linea=input().split()
        x=int(linea[0])
        y=int(linea[1])
        coordenadas.append((x,y))
    c = [int(x) for x in input().split()]
    k = [int(x) for x in input().split()]

    return n,coordenadas,c,k



def prim(n,coordenadas,c,k):

    clave =[float('inf')] *(n+1)
    pi = [None] *(n+1)
    visitado =[False] *(n+1)
    clave[0] =0
    
    for i in range(n+1):
       menor = float('inf')
       u=None
       for j in range(n+1):
           if visitado[j] == False and clave[j]<menor:
            menor=clave[j]
            u= j
       visitado[u] = True
       for v in range(1,n+1):
               if not visitado[v]:
                  if u == 0:
                     costo=c[v-1]
                  else:
                     x1,y1 =coordenadas[u-1]
                     x2,y2 =coordenadas[v-1]

                     costo = (k[u - 1] + k[v - 1]) * (
                             abs(x1 - x2) + abs(y1 - y2))
                  
                  if costo < clave[v]:
                     clave[v] = costo
                     pi[v]= u
    costo_total = 0
    routers = []
    cables = []

    for v in range(1, n + 1):
        costo_total += clave[v]

        if pi[v] == 0:
            routers.append(v)
        else:
            cables.append((v, pi[v]))

    return costo_total, routers, cables


n,coordenadas,c,k=recibir_entrada()

costo_total, routers, cables=prim(n,coordenadas,c,k)

print(costo_total)
print(len(routers))
print(*routers)
print(len(cables))

for a, b in cables:
    print(a, b)