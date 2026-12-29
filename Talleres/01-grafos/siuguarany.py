"""
Hace unas semanas descargamos la planilla de estudiantes que van a cursar Técnicas de Diseño de Algoritmos. Desde Secretaría Académica de la facultad, informaron que esta lista está ordenada lexicográficamente por apellido.

Pero al ver la planilla, encontramos que esto no era verdad: en algunos casos, los apellidos no estaban ordenados lexicográficamente en el sentido tradicional. Pero uno de los ayudantes, acostumbrado a pensar fuera de la caja, notó que si reordenamos las letras del alfabeto, entonces sí están ordenados lexicográficamente.

Tu tarea es determinar si existe un reorden de las letras del alfabeto inglés tal que la lista de apellidos queda ordenada lexicográficamente. En caso de que así sea, se debe encontrar dicho orden.

El orden lexicográfico se define de la siguiente manera. Cuando comparamos dos strings s
 y t
, primero buscamos el caracter más a la izquierda que difiera: si≠ti
. Si no existe tal posición (es decir, s
 es un prefijo de t
 o vice versa) el string más corto es el menor. Caso contrario, comparamos los caracteres si
 y ti
 de acuerdo a su orden en el alfabeto.

En este problema, se considera siempre el alfabeto inglés, que cuenta con las 26 letras entre la 'a' y la 'z' (sin ñ).

Input
La primera linea contiene un número natural n
 (1≤n≤100
): la cantidad de estudiantes.

Cada una de las siguientes n
 lineas contiene un string apellidoi
 (1≤|apellidoi|≤100
), el apellido del estudiante i
-esimo. Cada nombre contiene solamente letras minúsculas del alfabeto inglés. Todos los apellidos son distintos.

Output
Si existe un reorden de las letras del alfabeto tal que los apellidos queden ordenados lexicográficamente, imprimir cualquiera de esos reordenes como un string de largo 26 (permutación de las 26 letras del alfabeto inglés).

Caso contrario, imprimir la palabra "Impossible" (sin las comillas).
"""""

abecedarioNormal = "abcdefghijklmnopqrstuvwxyz"

def tomar_input():
    n=int(input())
    apellidos=[]
    for i in range(n):
        apellido=input()
        apellidos.append(apellido)
    return apellidos


def generar_grafo(apellidos):
    grafo ={letra: set() for letra in abecedarioNormal}

    if len(apellidos) ==1:
        return grafo

    else:
        for i in range(len(apellidos)-1):
            apellido1=apellidos[i]
            apellido2=apellidos[i+1]
            apellidoMasCorto=min(len(apellido1),len(apellido2))
            hayDif=False
            for j in range (apellidoMasCorto):
                if apellido1[j]!=apellido2[j]:
                    grafo[apellido1[j]].add(apellido2[j])
                    hayDif=True
                    break
        
            if not hayDif and len(apellido1)>len(apellido2):
                return None
    return grafo

def AbecedarioCambiado(grafo):
    gradoinicial={letra:0 for letra in abecedarioNormal}
    for letra in grafo:
        for vecino in grafo[letra]:
            gradoinicial[vecino]+=1
    
    disponibles=[letra for letra in abecedarioNormal if gradoinicial[letra]==0]
    i=0
    while i < len(disponibles):
        letra=disponibles[i]
        i+=1
        for vecino in grafo[letra]:
            gradoinicial[vecino]-=1
            if gradoinicial[vecino]==0:
                disponibles.append(vecino)
    return disponibles if len(disponibles)==26 else None

def main():
    apellidos=tomar_input()
    grafo=generar_grafo(apellidos)
    if grafo is None:
        print("Impossible")
        return
    res=AbecedarioCambiado(grafo)
    if res is None:
        print("Impossible")
    else:
            print("".join(res))
            return
main()