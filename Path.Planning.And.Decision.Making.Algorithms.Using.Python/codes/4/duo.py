import numpy as np
import matplotlib.pyplot as plt
import concurrent.futures

INF = float('inf')


def floyd_warshall_parallel(graph):
    n = len(graph)
    dist = np.copy(graph)

    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = []
        for k in range(n):
            futures.append(executor.submit(update_distances, dist, k))

        for future in concurrent.futures.as_completed(futures):
            pass

    return dist


def update_distances(dist, k):
    n = len(dist)
    for i in range(n):
        for j in range(n):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])


def visualize(graph, shortest_distances):
    plt.figure(figsize=(8, 6))
    plt.imshow(shortest_distances, cmap='viridis', interpolation='nearest')
    plt.colorbar(label='Shortest Distance')
    plt.xlabel('Destination')
    plt.ylabel('Source')
    plt.title('Shortest Distances Between Cities')
    plt.xticks(ticks=np.arange(len(graph)), labels=range(len(graph)))
    plt.yticks(ticks=np.arange(len(graph)), labels=range(len(graph)))
    plt.show()


# Example graph represented as adjacency matrix
graph = np.array([
    [0, 5, INF, 10],
    [INF, 0, 3, INF],
    [INF, INF, 0, 1],
    [INF, INF, INF, 0]
])

# Using Floyd-Warshall algorithm with parallel processing
shortest_distances = floyd_warshall_parallel(graph)
print("Shortest distances between every pair of vertices:")
print(shortest_distances)

# Visualize the shortest distances
visualize(graph, shortest_distances)
