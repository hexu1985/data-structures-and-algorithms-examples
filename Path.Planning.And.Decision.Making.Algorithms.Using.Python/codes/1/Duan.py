import heapq
import networkx as nx
import matplotlib.pyplot as plt


def dijkstra(road_network, start):
    travel_times = {Inter: float('inf') for Inter in road_network}
    travel_times[start] = 0
    predecessors = {Inter: None for Inter in road_network}

    pq = [(0, start)]
    while pq:
        current_travel_time, current_Inter = heapq.heappop(pq)
        if current_travel_time > travel_times[current_Inter]:
            continue
        for neighbor, time in road_network[current_Inter]:
            travel_time = current_travel_time + time
            if travel_time < travel_times[neighbor]:
                travel_times[neighbor] = travel_time
                predecessors[neighbor] = current_Inter
                heapq.heappush(pq, (travel_time, neighbor))

    return travel_times, predecessors


def shortest_path(road_network, start, end):
    travel_times, predecessors = dijkstra(road_network, start)
    path = []
    current_Inter = end
    while current_Inter is not None:
        path.insert(0, current_Inter)
        current_Inter = predecessors[current_Inter]
    return path


def visualize_road_network(road_network):
    G = nx.Graph()
    for Inter in road_network:
        G.add_node(Inter)
        for neighbor, time in road_network[Inter]:
            G.add_edge(Inter, neighbor, weight=time)

    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1500, font_size=12, font_weight='bold')

    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    plt.show()


def visualize_shortest_path(road_network, shortest_path):
    G = nx.Graph()
    for Inter in road_network:
        G.add_node(Inter)
        for neighbor, time in road_network[Inter]:
            G.add_edge(Inter, neighbor, weight=time)

    pos = nx.spring_layout(G)
    nx.draw(G, pos, with_labels=True, node_color='skyblue', node_size=1500, font_size=12, font_weight='bold')

    labels = nx.get_edge_attributes(G, 'weight')
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    shortest_path_edges = [(shortest_path[i], shortest_path[i + 1]) for i in range(len(shortest_path) - 1)]

    # 绘制加粗深黑色路径
    nx.draw_networkx_edges(G, pos, edgelist=shortest_path_edges, edge_color='black', width=4)  # 更粗，深黑色

    plt.show()


road_network = {
    'Inter 1': [('Inter 2', 5), ('Inter 3', 3)],
    'Inter 2': [('Inter 1', 5), ('Inter 3', 2), ('Inter 4', 4)],
    'Inter 3': [('Inter 1', 3), ('Inter 2', 2), ('Inter 4', 6)],
    'Inter 4': [('Inter 2', 4), ('Inter 3', 6)]
}

start_Inter = 'Inter 1'
end_Inter = 'Inter 4'
shortest_path = shortest_path(road_network, start_Inter, end_Inter)
print("最短路径:", shortest_path)

visualize_road_network(road_network)
visualize_shortest_path(road_network, shortest_path)
