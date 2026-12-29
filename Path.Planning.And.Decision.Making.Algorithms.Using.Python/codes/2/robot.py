import heapq
import random
import time
import matplotlib.pyplot as plt


class Node:
    def __init__(self, x, y, parent=None, g=0, h=0):
        self.x = x
        self.y = y
        self.parent = parent
        self.g = g  # 到达该节点的成本
        self.h = h  # 到达目标的启发式成本

    def f(self):
        return self.g + self.h

    def __lt__(self, other):
        return self.f() < other.f()


def heuristic(node, goal):
    return abs(node.x - goal.x) + abs(node.y - goal.y)


def update_obstacles(obstacles):
    for i in range(len(obstacles)):
        for j in range(len(obstacles[i])):
            if random.random() < 0.1:  # 10%的概率随机移动
                dx, dy = random.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
                new_x, new_y = i + dx, j + dy
                if 0 <= new_x < len(obstacles) and 0 <= new_y < len(obstacles[0]) and obstacles[new_x][new_y] == 0:
                    obstacles[i][j] = 0
                    obstacles[new_x][new_y] = 1


def astar(start, goal, obstacles):
    open_list = []
    closed_set = set()

    heapq.heappush(open_list, start)

    while open_list:
        current_node = heapq.heappop(open_list)

        if current_node.x == goal.x and current_node.y == goal.y:
            path = []
            while current_node:
                path.append((current_node.x, current_node.y))
                current_node = current_node.parent
            return path[::-1]

        closed_set.add((current_node.x, current_node.y))

        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            new_x, new_y = current_node.x + dx, current_node.y + dy

            if (new_x, new_y) in obstacles or new_x < 0 or new_x >= len(obstacles) or new_y < 0 or new_y >= len(
                    obstacles[0]):
                continue

            new_node = Node(new_x, new_y, current_node, current_node.g + 1, heuristic(Node(new_x, new_y), goal))
            if (new_x, new_y) not in closed_set:
                heapq.heappush(open_list, new_node)

    return None


def visualize_map(start, goal, obstacles, path):
    plt.figure(figsize=(8, 8))
    for i in range(len(obstacles)):
        for j in range(len(obstacles[i])):
            if obstacles[i][j] == 1:
                plt.scatter(j, i, color='black', marker='s', s=100)  # 障碍物
    for idx, pos in enumerate(path):
        if idx == 0:
            continue
        prev_pos = path[idx - 1]
        if (pos[0] != prev_pos[0]) or (pos[1] != prev_pos[1]):
            plt.plot([prev_pos[1], pos[1]], [prev_pos[0], pos[0]], color='cyan', linewidth=3)  # 连接路径点
        plt.scatter(pos[1], pos[0], color='blue', marker='o', s=100)  # 路径点

    plt.scatter(start.y, start.x, color='green', marker='o', s=100, label='Start')  # 起点
    plt.scatter(goal.y, goal.x, color='red', marker='o', s=100, label='Goal')  # 终点

    plt.gca().invert_yaxis()  # y轴翻转
    plt.grid(True)
    plt.legend()
    plt.show()

def main():
    obstacles = [[0, 0, 0, 0, 0],
                 [0, 1, 1, 0, 0],
                 [0, 0, 0, 0, 1],
                 [0, 1, 1, 1, 0],
                 [0, 0, 0, 0, 0]]

    start_x, start_y = 0, 0
    goal_x, goal_y = 4, 4

    start_node = Node(start_x, start_y)
    goal_node = Node(goal_x, goal_y)

    while True:
        update_obstacles(obstacles)  # 更新障碍物（移动的员工）
        path = astar(start_node, goal_node, obstacles)
        if path:
            print("Shortest Path:", path)
            visualize_map(start_node, goal_node, obstacles, path)
            break
        else:
            print("No path found. Retrying...")
            time.sleep(1)


if __name__ == "__main__":
    main()
