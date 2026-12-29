import time
import heapq

class Edge:
    def __init__(self, source, destination, weight):
        self.source = source
        self.destination = destination
        self.weight = weight

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.edges = []

    def add_edge(self, source, destination, weight):
        self.edges.append(Edge(source, destination, weight))

    def bellman_ford(self, start):
        distance = [float("inf")] * self.V
        distance[start] = 0

        # Relax all edges V-1 times
        for _ in range(self.V - 1):
            for edge in self.edges:
                if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[edge.destination]:
                    distance[edge.destination] = distance[edge.source] + edge.weight

        # Check for negative-weight cycles
        for edge in self.edges:
            if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[edge.destination]:
                return True

        return False

    def dijkstra(self, start):
        distance = [float("inf")] * self.V
        distance[start] = 0
        visited = [False] * self.V
        heap = [(0, start)]

        while heap:
            dist, u = heapq.heappop(heap)
            if visited[u]:
                continue
            visited[u] = True
            for edge in self.edges:
                if edge.source == u and distance[edge.destination] > dist + edge.weight:
                    distance[edge.destination] = dist + edge.weight
                    heapq.heappush(heap, (distance[edge.destination], edge.destination))

        return distance

    def astar(self, start, goal):
        distance = [float("inf")] * self.V
        distance[start] = 0
        heap = [(0, start)]

        while heap:
            dist, u = heapq.heappop(heap)
            if u == goal:
                break
            for edge in self.edges:
                if edge.source == u and distance[edge.destination] > dist + edge.weight:
                    distance[edge.destination] = dist + edge.weight
                    heapq.heappush(heap, (distance[edge.destination], edge.destination))

        return distance

# Generate a large-scale graph
def generate_large_graph(num_nodes, num_edges):
    graph = Graph(num_nodes)
    for i in range(num_edges):
        source = i % num_nodes
        destination = (i + 1) % num_nodes
        weight = 1
        graph.add_edge(source, destination, weight)
    return graph

# Compare the performance of Bellman-Ford, Dijkstra, and A* algorithms
def compare_algorithms(num_nodes, num_edges, start, goal):
    graph = generate_large_graph(num_nodes, num_edges)

    # Bellman-Ford
    start_time = time.time()
    has_negative_cycle = graph.bellman_ford(start)
    bellman_ford_time = time.time() - start_time

    # Dijkstra
    start_time = time.time()
    distance_dijkstra = graph.dijkstra(start)
    dijkstra_time = time.time() - start_time

    # A*
    start_time = time.time()
    distance_astar = graph.astar(start, goal)
    astar_time = time.time() - start_time

    print("Bellman-Ford运行时间：", bellman_ford_time)
    print("Dijkstra运行时间：", dijkstra_time)
    print("A*运行时间：", astar_time)

# Example usage
if __name__ == "__main__":
    num_nodes = 1000
    num_edges = 5000
    start = 0
    goal = 999
    compare_algorithms(num_nodes, num_edges, start, goal)
