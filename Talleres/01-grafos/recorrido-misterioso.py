def tomar_input():
    secuencia= []
    nodos= int(input())
    vecinos= [[] for i in range(nodos+1)]
    for i in range (nodos-1) :
        x,y = (map(int,input().split()))
        vecinos[x].append(y)
        vecinos[y].append(x)
    secuencia= list(map(int,input().split()))
    return nodos,vecinos,secuencia


def bfs(nodos,vecinos,secuencia):
    if secuencia[0] != 1:
        return False
    visitados = [False] * (nodos + 1)
    visitados[1] = True
    i=0
    indice = 1

    while i < nodos:
        v = secuencia[i]
        vecinos_no_visitados = {u for u in vecinos[v] if not visitados[u]}
        cantidad_vecinos = len(vecinos_no_visitados)

        for j in range(cantidad_vecinos):
            if indice >= nodos or secuencia[indice] not in vecinos_no_visitados:
                return False
            u = secuencia[indice]
            visitados[u] = True
            indice += 1
        i += 1

    return True


def main():
    nodos, vecinos, secuencia = tomar_input()
    if bfs(nodos, vecinos, secuencia):
        print("Yes")
    else:
        print("No")


main()
