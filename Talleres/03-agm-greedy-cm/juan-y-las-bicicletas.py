def recibir_entrada():
    t=int(input())
    casos=[]
    for _ in range(t):
        n, m = [int(x) for x in input().split()]

        G = [[] for _ in range(n + 1)]

        for _ in range(m):
            u, v, w = [int(x) for x in input().split()]

            G[u].append((v, w))
            G[v].append((u, w))

        s = [int(x) for x in input().split()]
        s = [0] + s
        casos.append((n, G, s))

    return casos


import heapq


def dijkstra(n, G, s):
    # dist[ciudad][bici]
    dist = [[float('inf')] * (n+1) for _ in range(n+1)]

    dist[1][1] = 0
    heap = [(0, 1, 1)]

    while heap:
        tiempo,u,bici=heapq.heappop(heap)
        if tiempo > dist[u][bici]:
            continue
        for v,w in G[u]:
            nuevot= tiempo+ w*s[bici]

            nuevabici = bici

            if s[v] < s[bici]:
                nuevabici=v
            if nuevot< dist[v][nuevabici]:
                dist[v][nuevabici] = nuevot
                heapq.heappush(heap, (nuevot, v, nuevabici))

    return min(dist[n])


casos = recibir_entrada()

for n, G, s in casos:
    print(dijkstra(n, G, s))
