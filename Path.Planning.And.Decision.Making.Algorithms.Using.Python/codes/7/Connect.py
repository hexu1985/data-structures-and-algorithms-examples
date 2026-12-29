import math
import random
import matplotlib.pyplot as plt


# 定义节点结构
class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y


# 计算两个节点之间的距离
def distance(n1, n2):
    return math.sqrt((n1.x - n2.x) ** 2 + (n1.y - n2.y) ** 2)


# 采样随机点
def sample_random_point():
    return Node(random.randint(0, 100), random.randint(0, 100))


# 扩展树
def extend(tree, q_new, step_size):
    q_nearest = min(tree, key=lambda n: distance(n, q_new))
    theta = math.atan2(q_new.y - q_nearest.y, q_new.x - q_nearest.x)
    x = q_nearest.x + step_size * math.cos(theta)
    y = q_nearest.y + step_size * math.sin(theta)
    q_new_extended = Node(x, y)
    tree.append(q_new_extended)
    return q_new_extended


# 检查是否连接两棵树
def is_connected(q1, q2, threshold):
    return distance(q1, q2) < threshold


# RRT_Connect 算法
def rrt_connect(start, goal, max_iter, step_size, threshold):
    tree_start, tree_goal = [start], [goal]
    path = []

    for _ in range(max_iter):
        # 从起始树扩展
        q_rand = sample_random_point()
        q_extended_start = extend(tree_start, q_rand, step_size)

        # 从目标树扩展
        q_extended_goal = extend(tree_goal, q_extended_start, step_size)

        # 检查是否连接
        if is_connected(q_extended_start, q_extended_goal, threshold):
            # 如果连接，构建路径并返回
            path = [start] + tree_start + [q_extended_start] + list(reversed(tree_goal)) + [goal]
            break

    return path


# 可视化路径规划的过程和结果
def visualize(start, goal, path, tree_start, tree_goal):
    plt.figure(figsize=(8, 6))

    # 绘制起始点和目标点
    plt.plot(start.x, start.y, 'go', markersize=10, label='Start')
    plt.plot(goal.x, goal.y, 'ro', markersize=10, label='Goal')

    # 绘制路径
    if path:
        path_x = [node.x for node in path]
        path_y = [node.y for node in path]
        plt.plot(path_x, path_y, 'b-', linewidth=2, label='Path')

    # 绘制树
    tree_start_x = [node.x for node in tree_start]
    tree_start_y = [node.y for node in tree_start]
    tree_goal_x = [node.x for node in tree_goal]
    tree_goal_y = [node.y for node in tree_goal]
    plt.plot(tree_start_x, tree_start_y, 'gx', label='Tree Start')
    plt.plot(tree_goal_x, tree_goal_y, 'rx', label='Tree Goal')

    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('RRT_Connect Path Planning')
    plt.legend()
    plt.grid(True)
    plt.show()


if __name__ == "__main__":
    start = Node(0, 0)  # 起始点
    goal = Node(10, 10)  # 目标点
    max_iter = 1000  # 最大迭代次数
    step_size = 1.0  # 扩展步长
    threshold = 1.0  # 连接阈值

    tree_start, tree_goal = [start], [goal]
    path = rrt_connect(start, goal, max_iter, step_size, threshold)

    if not path:
        print("Failed to find a path!")
    else:
        print("Found a path:")
        for node in path:
            print(f"({node.x}, {node.y})", end=" ")
        print()

    visualize(start, goal, path, tree_start, tree_goal)
