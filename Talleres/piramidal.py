"""
A. Esquema piramidal
time limit per test3 s.
memory limit per test256 MB
La corporación Pira-mi-dal cuenta con n
 socios-vendedores, numerados desde 1
 a n
. Cada socio-vendedor recibe los productos de la corporación Pira-mi-dal de a lo sumo un revendedor, que es otro socio-vendedor con un número distinto, pero algunos no tienen revendedor ya que consiguen los productos directamente de la corporación. Un socio-vendedor A
 es llamado superior de otro socio-vendedor B
 si se cumple al menos una de estas condiciones:

El socio-vendedor A
 es revendedor inmediato de B
El socio-vendedor B
 tiene un revendedor inmediato C
 tal que el socio-vendedor A
 es superior a C
.
La corporación Pira-mi-dal descree de toda forma geométrica circular. Por lo tanto, no permiten ningún ciclo en la cadena de reventa. Es decir, no existe ningún socio-vendedor que es superior a su propio revendedor inmediato.

Hoy, la corporación Pira-mi-dal está organizando la cena anual de socios-vendedores. Para eso, necesitan dividir a los n
 socios-vendedores entre distintas mesas. Cada socio-vendedor debe ser asignado a exactamente una mesa. Además, para evitar que los socios-fundadores noten el esquema de la corporación Pira-mi-dal, no se permite que un socio-vendedor se siente en la misma mesa que un superior suyo. Es decir, para toda mesa, no existen A
 y B
 tal que A
 es superior de B
. Las mesas pueden ser arbitrariamente grandes, por lo que NO tienen un límite de capacidad.

La corporación Pira-mi-dal recurre a vos para que los ayudes. La pregunta a responder es cuántas mesas son necesarias como mínimo para satisfacer los requerimientos.

Input
La primera línea contiene el número n
 (1≤n≤2000
) — la cantidad de socios-vendedores.

Las siguientes n
 lineas contienen los enteros pi
 (1≤pi≤n
 or pi=
-1). Cada pi
 es el revendedor inmediato del i
-esimo socio-vendedor. Si pi
 es -1, el socio-vendedor no tiene un revendedor inmediato.

Se garantiza que ningún socio-vendedor se revende a si mismo (pi≠i
), ni hay ciclos de reventa.

Output
Imprimir por consola un solo número natural: la cantidad de mesas necesarias.

Examples
InputCopy
6
2
3
4
-1
4
3
OutputCopy
4
Note
En el ejemplo, hacen falta 4 mesas. Una posible asignación es:

Socio-vendedor 4
Socios-vendedores 3 y 5
Socios-vendedores 2 y 6
Socio-vendedor 1
Notar que la respuesta al problema es la cantidad de mesas necesarias, no la asignación de socios-vendedores a esas mesas.


"""

def tomar_input():

    n= int(input())
    p= [None] + [int(input()) for i in range (n)]
    return n,p

def contar_mesas(n,p):
    max_mesas= 0
    for i in range(1,n+1):
        mesas= 0
        actual= i
        while p[actual]!= -1:
            mesas+= 1
            actual= p[actual]
        max_mesas= max(max_mesas,mesas)
    return max_mesas+1


def main():
    n,p= tomar_input()
    max_mesas= contar_mesas(n,p)
    print(max_mesas)

main()