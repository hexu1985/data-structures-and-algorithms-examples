import heapq
import matplotlib.pyplot as plt
import numpy as np

def dijkstra(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    distances = { (r, c): float('inf') for r in range(rows) for c in range(cols) }
    distances[start] = 0
    predecessors = { (r, c): None for r in range(rows) for c in range(cols) }

    pq = [(0, start)]
    while pq:
        current_distance, current_node = heapq.heappop(pq)
        if current_distance > distances[current_node]:
            continue
        r, c = current_node
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                distance = current_distance + 1
                if distance < distances[(nr, nc)]:
                    distances[(nr, nc)] = distance
                    predecessors[(nr, nc)] = current_node
                    heapq.heappush(pq, (distance, (nr, nc)))

    path = []
    current_node = goal
    while current_node is not None:
        path.insert(0, current_node)
        current_node = predecessors[current_node]

    return path

def visualize_grid(grid, path=None):
    rows, cols = len(grid), len(grid[0])
    fig, ax = plt.subplots()
    ax.imshow(grid, cmap='Greys')

    if path:
        path = np.array(path)
        # 画路径，使用黑色线条连接路径点
        ax.plot(path[:, 1], path[:, 0], color='black', marker='o', markersize=6, linestyle='-', linewidth=2)

    plt.show()

# 定义一个简单的二维网格地图，其中0表示可通行，1表示障碍物
grid = [
    [0, 0, 0, 0, 1],
    [0, 1, 0, 1, 0],
    [0, 1, 0, 1, 0],
    [0, 0, 0, 0, 0],
    [1, 1, 0, 1, 0]
]

start = (0, 0)
goal = (3, 4)

path = dijkstra(grid, start, goal)
print("最短路径:", path)

visualize_grid(grid, path)
