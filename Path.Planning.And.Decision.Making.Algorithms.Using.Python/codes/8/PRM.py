import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial import KDTree

class PRM:
    def __init__(self, num_samples, num_neighbors, start, goal, environment_bounds, obstacles):
        self.num_samples = num_samples
        self.num_neighbors = num_neighbors
        self.start = start
        self.goal = goal
        self.environment_bounds = environment_bounds
        self.samples = []
        self.graph = {}
        self.obstacles = obstacles

    def generate_samples(self):
        self.samples = np.random.rand(self.num_samples, 2) * np.array(self.environment_bounds)

    def collision_free(self, point):
        # Check if the point is within bounds and not colliding with any obstacles
        x, y = point
        if (x < 0 or x > self.environment_bounds[0] or
            y < 0 or y > self.environment_bounds[1]):
            return False
        for obstacle in self.obstacles:
            if np.linalg.norm(point - obstacle) < 1:
                return False
        return True

    def find_neighbors(self, point):
        distances, indices = self.kd_tree.query([point], k=self.num_neighbors)
        neighbors = [self.samples[i] for i in indices[0]]
        return neighbors

    def construct_graph(self):
        self.generate_samples()
        self.kd_tree = KDTree(self.samples)
        for sample in self.samples:
            if not self.collision_free(sample):
                continue
            neighbors = self.find_neighbors(sample)
            self.graph[tuple(sample)] = [tuple(neighbor) for neighbor in neighbors if self.collision_free(neighbor)]

    def plot(self, path=None):
        plt.figure()
        for node, neighbors in self.graph.items():
            plt.scatter(node[0], node[1], color='blue')
            for neighbor in neighbors:
                if self.collision_free(neighbor):
                    plt.plot([node[0], neighbor[0]], [node[1], neighbor[1]], color='black')
        for obstacle in self.obstacles:
            circle = plt.Circle(obstacle, 1, color='red')
            plt.gca().add_patch(circle)
        plt.scatter(self.start[0], self.start[1], color='blue', label='Start')
        plt.scatter(self.goal[0], self.goal[1], color='green', label='Goal')
        if path:
            plt.plot(*zip(*path), color='red', linewidth=2, label='Shortest Path')
        plt.xlim(0, self.environment_bounds[0])
        plt.ylim(0, self.environment_bounds[1])
        plt.title('PRM Graph with Obstacles')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.legend()
        plt.grid(True)
        plt.show()

    def find_shortest_path(self):
        start_index = np.argmin(np.linalg.norm(self.samples - self.start, axis=1))
        goal_index = np.argmin(np.linalg.norm(self.samples - self.goal, axis=1))
        path = self.shortest_path(self.samples, start_index, goal_index)
        return path

    def shortest_path(self, points, start_index, goal_index):
        graph = {tuple(point): [] for point in points}
        for point, neighbors in self.graph.items():
            for neighbor in neighbors:
                graph[tuple(point)].append(tuple(neighbor))
                graph[tuple(neighbor)].append(tuple(point))

        visited = set()
        queue = [[tuple(points[start_index])]]
        while queue:
            path = queue.pop(0)
            node = path[-1]
            if node == tuple(points[goal_index]):
                return path
            if node not in visited:
                visited.add(node)
                for neighbor in graph[node]:
                    new_path = list(path)
                    new_path.append(neighbor)
                    queue.append(new_path)

# Example usage
obstacles = np.array([[3, 3], [7, 7], [5, 3], [3, 5], [7, 5], [5, 7]])
start = [1, 1]
goal = [9, 9]
prm = PRM(num_samples=200, num_neighbors=10, start=start, goal=goal, environment_bounds=[10, 10], obstacles=obstacles)
prm.construct_graph()
shortest_path = prm.find_shortest_path()
prm.plot(shortest_path)
