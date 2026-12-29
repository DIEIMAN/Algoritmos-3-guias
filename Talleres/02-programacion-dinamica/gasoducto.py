"""
B. Gasoducto
time limit per test2 s.
memory limit per test256 MB
Sos responsable de instalar un gasoducto a lo largo de una ruta. Consideremos la ruta (para simplificar) como un segmento [0,n]
 sobre el eje OX
. La ruta puede tener varios cruces, pero para simplificar denotaremos cada cruce como un intervalo (x,x+1)
 con x
 entero. Así, podemos representar la ruta como una cadena binaria de n
 caracteres, donde el carácter 0 significa que el intervalo actual no contiene un cruce, y 1 significa que hay un cruce.

Normalmente, podemos instalar el gasoducto a lo largo de la ruta a una altura de 1
 unidad, con pilares de soporte en cada punto entero (es decir, si somos responsables de la ruta [0,n]
, debemos instalar n+1
 pilares). Pero en los cruces debemos elevar el gasoducto hasta la altura 2
, para que no obstruya el paso de los autos.

Podemos hacerlo insertando varias líneas en forma de zigzag. Cada zigzag puede representarse como un segmento [x,x+1]
 con x
 entero, formado por tres partes: 0.5
 unidades de tubería horizontal + 1
 unidad de tubería vertical + 0.5
 de horizontal. Notar que si el gasoducto está actualmente a altura 2
, los pilares que lo sostienen también deben tener una longitud de 2
 unidades.


Cada unidad de gasoducto nos cuesta a
 tda-coins, y cada unidad de pilar, b
 tda-coins. Por eso, no siempre es óptimo poner todo el gasoducto a altura 2
. Hallar la forma del gasoducto de costo mínimo posible y calcular ese costo.

Notar que debés empezar y terminar el gasoducto a altura 1
 y, además, se garantiza que el primer y el último carácter de la cadena de entrada son iguales a 0.

Input
La primera línea contiene un entero T
 (1≤T≤100
), la cantidad de consultas. Las siguientes 2⋅T
 líneas contienen consultas independientes, una consulta cada dos líneas.

La primera línea contiene tres enteros n
, a
, b
 (2≤n≤2⋅105
, 1≤a≤108
, 1≤b≤108
): la longitud de la ruta, el costo de una unidad de gasoducto y el costo de una unidad de pilar, respectivamente.

La segunda línea contiene la cadena binaria s
 (|s|=n
, si∈{0,1}
, s1=sn=0
), la descripción de la ruta.

Se garantiza que la longitud total de todas las cadenas s
 no supera 2⋅105
.

Output
Imprimir T
 enteros, uno por consulta. Para cada consulta, imprimir el costo mínimo posible del gasoducto construido.

Example
InputCopy
4
8 2 5
00110010
8 1 1
00110010
9 100000000 100000000
010101010
2 5 1
00
OutputCopy
94
25
2900000000
13
Note
El gasoducto óptimo para la primera consulta se muestra en la imagen de arriba.

El gasoducto óptimo para la segunda consulta se muestra abajo:


El gasoducto óptimo (y el único posible) para la tercera consulta se muestra abajo:


El gasoducto óptimo para la cuarta consulta se muestra abajo:




"""


def recibir_entrada():
    t = int(input())
    consultas = []
    for i in range(t):
        datos = [int(x) for x in input().split()]
        n = datos[0]
        a = datos[1]
        b = datos[2]
        s = input().strip()
        consultas.append((n, a, b, s))
    return consultas

def calcular_costo_minimo(n,a,b,s):


    inf=10**20
    cMabajo=a+b
    cMarriba=a+2*b
    cSubir=2*a +2*b
    cBajar=2*a+b
    
    caminosAbajo = [-1] * n
    caminosArriba = [-1] * n
    
    caminosAbajo[n-1]=cMabajo
    caminosArriba[n-1]=cBajar

    
    for j in range(n-2,-1,-1):
        
                    
        if s[j]== '1':
            caminosAbajo[j] =inf
            caminosArriba[j] = cMarriba + caminosArriba[j+1]

        elif s[j]== '0':

            caminosAbajo[j]= min( 
                            cMabajo+ caminosAbajo[j+1],
                            cSubir+ caminosArriba[j+1]
            )
            
        

            caminosArriba[j]= min(
                            cMarriba + caminosArriba[j+1],
                            cBajar + caminosAbajo[j+1])
       

    return b +caminosAbajo[0]

consultas = recibir_entrada()


for consulta in consultas:
    print(calcular_costo_minimo(*consulta))