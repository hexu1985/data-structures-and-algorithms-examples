import heapq
import networkx as nx
import matplotlib.pyplot as plt

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}
    distances[start] = 0
    predecessors = {node: None for node in graph}
    pq = [(0, start)]
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        if current_distance > distances[current_node]:
            continue
        for neighbor, weight in graph[current_node]:
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                predecessors[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))

    return distances, predecessors

def shortest_path(graph, start, end):
    distances, predecessors = dijkstra(graph, start)
    path = []
    current_node = end
    while current_node is not None:
        path.insert(0, current_node)
        current_node = predecessors[current_node]
    return path

def visualize_graph(graph, shortest_path):
    G = nx.DiGraph()
    for node in graph:
        for neighbor, weight in graph[node]:
            G.add_edge(node, neighbor, weight=weight)

    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1500, font_size=12, font_weight='bold')

    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    # 画出最短路径，使用黑色加粗线条
    shortest_path_edges = [(shortest_path[i], shortest_path[i + 1]) for i in range(len(shortest_path) - 1)]
    nx.draw_networkx_edges(G, pos, edgelist=shortest_path_edges, edge_color='black', width=3)  # 黑色加粗线条

    plt.show()

# 创建包含负权边的城市道路网络图
graph = {
    'A': [('B', 2), ('C', 3)],
    'B': [('C', -5), ('D', 1)],
    'C': [('D', 2)],
    'D': []
}

# 计算最短路径
start_node = 'A'
end_node = 'D'
shortest_path = shortest_path(graph, start_node, end_node)
print("最短路径:", shortest_path)

# 可视化图形和最短路径
visualize_graph(graph, shortest_path)

