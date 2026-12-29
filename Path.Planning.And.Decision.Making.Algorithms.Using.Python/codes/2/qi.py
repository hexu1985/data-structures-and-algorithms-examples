import heapq
import matplotlib.pyplot as plt
import numpy as np


class Node:
    def __init__(self, x, y, parent=None, g=0, h=0, speed=1):
        self.x = x
        self.y = y
        self.parent = parent
        self.g = g  # 到达该节点的成本
        self.h = h  # 到达目标的启发式成本
        self.speed = speed  # 该节点的速度限制

    def f(self):
        return self.g + self.h

    def __lt__(self, other):
        return self.f() < other.f()


def heuristic(node, goal):
    return abs(node.x - goal.x) + abs(node.y - goal.y)


def astar(start, goal, grid, speeds):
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
            return path[::-1], True

        closed_set.add((current_node.x, current_node.y))

        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            new_x, new_y = current_node.x + dx, current_node.y + dy

            if 0 <= new_x < len(grid) and 0 <= new_y < len(grid[0]) and grid[new_x][new_y] == 0 and (
            new_x, new_y) not in closed_set:
                speed = speeds[new_x][new_y]
                new_node = Node(new_x, new_y, current_node, current_node.g + (1 / speed),
                                heuristic(Node(new_x, new_y), goal), speed)
                heapq.heappush(open_list, new_node)

    return [], False


def visualize_path(grid, path, start, goal):
    grid = np.array(grid)
    for x, y in path:
        grid[x][y] = 2
    grid[start[0]][start[1]] = 3
    grid[goal[0]][goal[1]] = 4

    plt.imshow(grid, cmap=plt.cm.get_cmap('viridis', 5), interpolation='nearest')
    plt.colorbar(ticks=[0, 1, 2, 3, 4],
                 format=plt.FuncFormatter(lambda val, loc: ['Road', 'Obstacle', 'Path', 'Start', 'Goal'][int(val)]))
    plt.title('Shortest Path')
    plt.show()


def main():
    grid = [
        [0, 0, 1, 0, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0, 0]
    ]

    speeds = [
        [1, 1, 0, 1, 1, 1],
        [1, 1, 0, 1, 1, 1],
        [1, 1, 1, 1, 0, 1],
        [1, 1, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1]
    ]

    start_x, start_y = 0, 0
    goal_x, goal_y = 4, 5

    start_node = Node(start_x, start_y)
    goal_node = Node(goal_x, goal_y)

    path, found = astar(start_node, goal_node, grid, speeds)
    if found:
        print("Shortest Path:", path)
        visualize_path(grid, path, (start_x, start_y), (goal_x, goal_y))
    else:
        print("No path found.")


if __name__ == "__main__":
    main()
