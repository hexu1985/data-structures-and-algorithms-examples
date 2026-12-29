import matplotlib.pyplot as plt
import numpy as np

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

        # Visualization using Matplotlib
        plt.figure(figsize=(8, 6))
        for edge in self.edges:
            plt.plot([edge.source, edge.destination], [0, edge.weight], 'bo-', linewidth=1, markersize=8, alpha=0.7)

        # Highlight shortest path
        shortest_path = []
        for edge in self.edges:
            if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight == distance[edge.destination]:
                shortest_path.append((edge.source, edge.destination))

        for path in shortest_path:
            plt.plot([path[0], path[1]], [0, self.edges[path[1]].weight], 'g-', linewidth=2)

        plt.scatter(start, 0, color='red', label='Start', zorder=5)
        plt.title("Shortest Paths from Source")
        plt.xlabel("Nodes")
        plt.ylabel("Shortest Distance")
        plt.xticks(range(self.V))
        plt.grid(True)
        plt.legend()
        plt.show()

# Example usage
if __name__ == "__main__":
    graph = Graph(6)
    graph.add_edge(0, 1, 4)
    graph.add_edge(0, 2, 2)
    graph.add_edge(1, 3, 3)
    graph.add_edge(2, 3, 5)
    graph.add_edge(3, 4, 2)
    graph.add_edge(4, 5, 3)
    graph.add_edge(5, 2, 1)

    graph.bellman_ford(0)
