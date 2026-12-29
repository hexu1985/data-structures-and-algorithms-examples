import math
import random
import matplotlib.pyplot as plt

# 定义节点类
class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# 计算两个节点之间的距离
def distance(n1, n2):
    return math.sqrt((n1.x - n2.x)**2 + (n1.y - n2.y)**2)

# 扩展函数
def extend(nearest, rand, max_distance):
    d = distance(nearest, rand)
    if d <= max_distance:
        return rand
    else:
        theta = math.atan2(rand.y - nearest.y, rand.x - nearest.x)
        x = nearest.x + max_distance * math.cos(theta)
        y = nearest.y + max_distance * math.sin(theta)
        return Node(x, y)

# 主函数
def main():
    q_init = Node(0, 0)  # 起始点
    q_goal = Node(10, 10)  # 目标点
    V = [q_init]  # 存储节点的集合

    iterations = 100  # 迭代次数
    max_distance = 1.0  # 最大扩展距离

    for i in range(iterations):
        # 采样随机点
        q_rand = Node(random.uniform(0, 100), random.uniform(0, 100))

        # 找到距离随机点最近的节点
        q_nearest = V[0]
        for node in V:
            if distance(node, q_rand) < distance(q_nearest, q_rand):
                q_nearest = node

        # 扩展树
        q_new = extend(q_nearest, q_rand, max_distance)
        V.append(q_new)

    # 输出节点集合
    print("Nodes:")
    for node in V:
        print("(", node.x, ",", node.y, ")", end=" ")
    print()

    # 绘制节点和路径
    plt.figure(figsize=(8, 8))
    plt.plot([node.x for node in V], [node.y for node in V], 'bo', markersize=3)  # 绘制节点
    plt.plot([q_init.x, q_goal.x], [q_init.y, q_goal.y], 'r-')  # 绘制起点和终点之间的路径
    plt.plot(q_init.x, q_init.y, 'go', label='Start')  # 绘制起点
    plt.plot(q_goal.x, q_goal.y, 'ro', label='Goal')  # 绘制终点
    plt.xlabel('X')
    plt.ylabel('Y')
    plt.title('RRT Algorithm Visualization')
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    main()
