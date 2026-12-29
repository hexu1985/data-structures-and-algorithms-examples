import random
import math
import matplotlib.pyplot as plt

# 定义节点结构
class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# 计算两个节点之间的距离
def distance(n1, n2):
    return math.sqrt((n1.x - n2.x) ** 2 + (n1.y - n2.y) ** 2)

# 根据概率P选择目标点
def chose_target(qrand, qgoal, P):
    if random.random() < P:
        return qgoal
    else:
        return qrand

# 找到距离目标点最近的节点
def nearest(V, q):
    nearest_node = V[0]
    min_dist = distance(nearest_node, q)
    for node in V:
        dist = distance(node, q)
        if dist < min_dist:
            nearest_node = node
            min_dist = dist
    return nearest_node

# 在节点qnearest和目标点q之间进行局部扩展，得到新节点
def steer(qnearest, q):
    theta = math.atan2(q.y - qnearest.y, q.x - qnearest.x)
    x = qnearest.x + math.cos(theta)
    y = qnearest.y + math.sin(theta)
    return Node(x, y)

# 判断从节点qnearest到节点qnew的路径是否避开障碍物
def obstacle_free(qnearest, qnew):
    # 在这里假设路径是始终可行的
    return True

# Extend函数，实现基于概率P的RRT算法的扩展操作
def extend(V, qrand, qgoal, P):
    q = chose_target(qrand, qgoal, P)
    qnearest = nearest(V, q)
    qnew = steer(qnearest, q)
    if obstacle_free(qnearest, qnew):
        V.append(qnew)
    return V

# 可视化函数，绘制节点集合和边集合
def visualize(V, E, q_init, q_goal):
    fig, ax = plt.subplots()

    for node in V:
        ax.plot(node.x, node.y, 'bo')

    for edge in E:
        ax.plot([edge[0].x, edge[1].x], [edge[0].y, edge[1].y], 'k-')

    ax.plot(q_init.x, q_init.y, 'go')  # 起始点
    ax.plot(q_goal.x, q_goal.y, 'ro')  # 目标点

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_title('Probabilistic RRT Visualization')

    plt.show()

# 主函数
def main():
    random.seed()  # 初始化随机种子

    q_init = Node(0, 0)  # 起始点
    q_goal = Node(10, 10)  # 目标点
    V = [q_init]  # 存储节点的集合
    E = []  # 存储边的集合

    iterations = 50  # 迭代次数
    P = 0.9  # 概率P

    for _ in range(iterations):
        # 采样随机点
        q_rand = Node(random.randint(0, 100), random.randint(0, 100))

        # 扩展树
        q_nearest = nearest(V, q_rand)
        q_new = steer(q_nearest, q_rand)
        if obstacle_free(q_nearest, q_new):
            V.append(q_new)
            E.append((q_nearest, q_new))

    # 输出节点集合和边集合
    print("Nodes:", end=" ")
    for node in V:
        print(f"({node.x}, {node.y})", end=" ")
    print()

    # 可视化
    visualize(V, E, q_init, q_goal)

if __name__ == "__main__":
    main()
