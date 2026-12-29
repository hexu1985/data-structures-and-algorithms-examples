import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

# 实现 Bellman-Ford 算法检测负权回路
def bellman_ford(graph, source):
    # 初始化距离和前驱节点数组
    n = len(graph)
    dist = [float('inf')] * n
    pred = [None] * n
    dist[source] = 0

    # 重复松弛边
    for _ in range(n - 1):
        for u in range(n):
            for v in range(n):
                if graph[u][v] != 0 and dist[u] + graph[u][v] < dist[v]:
                    dist[v] = dist[u] + graph[u][v]
                    pred[v] = u

    # 检查是否存在负权回路
    for u in range(n):
        for v in range(n):
            if graph[u][v] != 0 and dist[u] + graph[u][v] < dist[v]:
                return True, None

    return False, dist

# 实现 Floyd-Warshall 算法计算最短距离
def floyd_warshall(graph):
    n = len(graph)
    dist = np.array(graph)

    for k in range(n):
        for i in range(n):
            for j in range(n):
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    return dist

# 可视化图形
def visualize(graph):
    G = nx.from_numpy_array(np.array(graph), create_using=nx.DiGraph)

    # 使用圆形布局
    pos = nx.circular_layout(G)
    nx.draw(G, pos, with_labels=True, node_size=1000, node_color="skyblue", font_size=12, font_weight="bold",
            arrowsize=20)
    labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    plt.title("Graph Visualization")
    plt.show()

# 例子中的图以邻接矩阵表示
graph = [
    [0, -1, 4, 0, 0],
    [0, 0, 3, 2, 2],
    [0, 0, 0, 0, 0],
    [0, 1, 5, 0, 0],
    [0, 0, 0, -3, 0]
]

# 使用 Bellman-Ford 算法检测负权回路
has_negative_cycle, _ = bellman_ford(graph, 0)
if has_negative_cycle:
    print("The graph contains a negative weight cycle.")
else:
    print("The graph does not contain a negative weight cycle.")

# 如果没有负权回路，则进行 Floyd-Warshall 算法
if not has_negative_cycle:
    shortest_distances = floyd_warshall(graph)
    print("Shortest distances between every pair of vertices:")
    print(shortest_distances)

    # 可视化图形
    visualize(graph)
