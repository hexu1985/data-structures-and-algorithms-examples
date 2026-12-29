from heapq import heappop, heappush

INF = float('inf')


def floyd_warshall(graph):
    n = len(graph)
    dist = [[0 if i == j else graph[i][j] if graph[i][j] != 0 else INF for j in range(n)] for i in range(n)]

    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist


def dijkstra(graph, start):
    n = len(graph)
    dist = [INF] * n
    dist[start] = 0
    visited = [False] * n
    pq = [(0, start)]

    while pq:
        d, u = heappop(pq)
        if visited[u]:
            continue
        visited[u] = True
        for v in range(n):
            if graph[u][v] != 0 and dist[u] + graph[u][v] < dist[v]:
                dist[v] = dist[u] + graph[u][v]
                heappush(pq, (dist[v], v))

    return dist


def bellman_ford(graph, start):
    n = len(graph)
    dist = [INF] * n
    dist[start] = 0

    for _ in range(n - 1):
        for u in range(n):
            for v in range(n):
                if graph[u][v] != 0 and dist[u] + graph[u][v] < dist[v]:
                    dist[v] = dist[u] + graph[u][v]

    return dist


def astar(graph, start, goal):
    n = len(graph)
    open_list = [(0, start)]
    g = {start: 0}

    while open_list:
        f, u = heappop(open_list)
        if u == goal:
            return g[u]
        for v in range(n):
            if graph[u][v] != 0:
                new_g = g[u] + graph[u][v]
                if v not in g or new_g < g[v]:
                    g[v] = new_g
                    heappush(open_list, (new_g + heuristic(v, goal), v))

    return INF


def heuristic(u, v):
    # 简单的启发式函数，返回节点到目标节点的距离
    return abs(u - v)


# Example graph represented as adjacency matrix
graph = [
    [0, 5, 0, 10],
    [0, 0, 3, 0],
    [0, 0, 0, 1],
    [0, 0, 0, 0]
]

start = 0
goal = 3

# Floyd-Warshall
print("Floyd-Warshall:")
print(floyd_warshall(graph))

# Dijkstra
print("\nDijkstra:")
print(dijkstra(graph, start))

# Bellman-Ford
print("\nBellman-Ford:")
print(bellman_ford(graph, start))

# A*
print("\nA*:")
print(astar(graph, start, goal))
