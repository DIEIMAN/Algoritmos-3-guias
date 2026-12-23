"""
A. Vacaciones
time limit per test2 s
memory limit per test256 MB
¡Vasya tiene n
 días de vacaciones! Por eso decidió mejorar sus habilidades informáticas y hacer deporte. Vasya conoce la siguiente información sobre cada uno de estos n
 días: si el gimnasio está abierto y si se realiza una competencia por internet ese día. Para el i
-ésimo día hay cuatro opciones:

1.ese día el gimnasio está cerrado y no se realiza la competencia por internet;
2.ese día el gimnasio está cerrado y se realiza la competencia por internet;
3.ese día el gimnasio está abierto y no se realiza la competencia por internet;
4.ese día el gimnasio está abierto y se realiza la competencia por internet.
Cada día, Vasya puede descansar, participar en la competencia por internet (si se realiza ese día) o hacer deporte (si el gimnasio está abierto ese día).

Hallar la cantidad mínima de días en los que Vasya descansará (es decir, en los que no hace deporte ni participa en la competencia por internet). La única restricción que tiene Vasya es que no quiere hacer la misma actividad dos días consecutivos: es decir, no hará deporte dos días consecutivos ni participará en la competencia por internet dos días consecutivos.

Input
La primera línea contiene un entero positivo n
 (1≤n≤100
), la cantidad de días de vacaciones de Vasya.

La segunda línea contiene la secuencia de enteros a1,a2,…,an
 (0≤ai≤3
) separados por espacios, donde:

ai
 es igual a 0 si el i
-ésimo día de vacaciones el gimnasio está cerrado y no se realiza la competencia por internet;
ai
 es igual a 1 si el i
-ésimo día de vacaciones el gimnasio está cerrado, pero se realiza la competencia por internet;
ai
 es igual a 2 si el i
-ésimo día de vacaciones el gimnasio está abierto y no se realiza la competencia por internet;
ai
 es igual a 3 si el i
-ésimo día de vacaciones el gimnasio está abierto y se realiza la competencia por internet.
Output
Imprimir la cantidad mínima posible de días en los que Vasya descansará. Recordar que Vasya se niega a:

hacer deporte dos días consecutivos;
participar en la competencia por internet dos días consecutivos.
Examples
InputCopy
4
1 3 2 0
OutputCopy
2
InputCopy
7
1 3 3 2 1 2 3
OutputCopy
0
InputCopy
2
2 2
OutputCopy
1
Note
En el primer caso de prueba, Vasya puede participar en la competencia por internet el día 1 y hacer deporte el día 3. Así, descansará solo 2 días.

En el segundo caso de prueba, Vasya debe participar en las competencias por internet de los días 1, 3, 5 y 7, y hacer deporte los demás días. Así, no descansará ningún día.

En el tercer caso de prueba, Vasya puede hacer deporte el día 1 o el día 2. No puede hacer deporte ambos días, porque violaría su restricción. Así, descansará solo un día.

"""



def recibir_input():
    n= int(input())
    dias = [int(tipo_de_dia) for tipo_de_dia in input().split()]

    return n, dias

memoria={}


def max_dias_de_descanso(n,dias,i=0, actividad_anterior=-1):
    dias_de_descanso = 0

    estado=(actividad_anterior,i)
    if estado in memoria:
        return memoria[estado]

    for j in range(i,n):

        
        if dias[j] == 0:
            dias_de_descanso += 1
            actividad_anterior =0
            memoria[estado] = dias_de_descanso
        if dias[j] == 1:
            if actividad_anterior !=1:
                actividad_anterior =1
                memoria[estado] = dias_de_descanso
            else:
                dias_de_descanso += 1
                actividad_anterior =0
                memoria[estado] = dias_de_descanso       
        if dias[j] == 2:
            if actividad_anterior !=2:
                actividad_anterior =2
                memoria[estado] = dias_de_descanso
            else:
                dias_de_descanso += 1
                actividad_anterior =0
                memoria[estado] = dias_de_descanso
        if dias[j] == 3:
            if actividad_anterior ==1:
                actividad_anterior =2
            elif actividad_anterior ==2:
                actividad_anterior =1
            else:
                 
                if j==n-1:
                    actividad_anterior =1
                else:
                    camino_gym =max_dias_de_descanso(n,dias, j+1, 2)
                    camino_competencia =max_dias_de_descanso(n,dias, j+1, 1)
                    memoria[estado] =dias_de_descanso + min(camino_gym, camino_competencia)
                    return memoria[estado]
                    
              
    return dias_de_descanso

print(max_dias_de_descanso(*recibir_input()))