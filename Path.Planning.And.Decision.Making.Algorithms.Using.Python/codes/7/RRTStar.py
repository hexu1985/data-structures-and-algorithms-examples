import numpy as np
import matplotlib.pyplot as plt
# 定义节点类
class Node:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.parent = None
        self.cost = 0  # 添加代价属性，默认为0

# 定义 RRT* 类
class RRTStar:
    def __init__(self, start, goal, obstacles, max_iter=1000, step_size=5, min_distance=5):
        self.start = Node(start[0], start[1])
        self.goal = Node(goal[0], goal[1])
        self.obstacles = obstacles
        self.max_iter = max_iter
        self.step_size = step_size
        self.min_distance = min_distance
        self.nodes = [self.start]

    # 欧几里得距离
    def distance(self, node1, node2):
        return np.sqrt((node1.x - node2.x)**2 + (node1.y - node2.y)**2)

    # 在随机点周围采样
    def sample_point(self):
        if np.random.rand() < 0.9:
            return np.random.uniform(0, 600), np.random.uniform(0, 400)  # 定义随机采样的范围
        else:
            return self.goal.x, self.goal.y  # 使得采样点有概率落在目标点附近

    # 寻找最近节点
    def nearest_node(self, point):
        point_node = Node(point[0], point[1])
        distances = [self.distance(node, point_node) for node in self.nodes]
        nearest_node = self.nodes[np.argmin(distances)]
        return nearest_node

    # 检查两点之间是否存在障碍物
    def is_collision_free(self, node1, node2):
        for obstacle in self.obstacles:
            if obstacle[0] <= node1.x <= obstacle[2] and obstacle[1] <= node1.y <= obstacle[3]:
                return False
            if obstacle[0] <= node2.x <= obstacle[2] and obstacle[1] <= node2.y <= obstacle[3]:
                return False
        return True

    # 扩展树
    def expand_tree(self):
        for _ in range(self.max_iter):
            rand_point = self.sample_point()
            nearest_node = self.nearest_node(rand_point)

            theta = np.arctan2(rand_point[1] - nearest_node.y, rand_point[0] - nearest_node.x)
            new_point = (nearest_node.x + self.step_size * np.cos(theta), nearest_node.y + self.step_size * np.sin(theta))
            new_node = Node(new_point[0], new_point[1])

            if self.is_collision_free(nearest_node, new_node):
                near_nodes = [node for node in self.nodes if self.distance(node, new_node) < self.min_distance]
                min_cost_node = nearest_node
                min_cost = self.distance(nearest_node, new_node)

                for near_node in near_nodes:
                    if self.is_collision_free(near_node, new_node):
                        cost = near_node.cost + self.distance(near_node, new_node)
                        if cost < min_cost:
                            min_cost = cost
                            min_cost_node = near_node

                new_node.cost = min_cost
                new_node.parent = min_cost_node
                self.nodes.append(new_node)

                for near_node in near_nodes:
                    if self.distance(near_node, new_node) < self.min_distance and near_node.cost + self.distance(near_node, new_node) < new_node.cost:
                        new_node.parent = near_node
                        new_node.cost = near_node.cost + self.distance(near_node, new_node)

            if self.distance(new_node, self.goal) < self.min_distance and self.is_collision_free(new_node, self.goal):
                self.goal.parent = new_node
                self.nodes.append(self.goal)
                return

    # 回溯路径
    def backtrack_path(self):
        path = []
        current_node = self.goal
        while current_node is not None:
            path.append((current_node.x, current_node.y))
            current_node = current_node.parent
        path.reverse()
        return path

    # 绘制路径和障碍物
    def plot(self, path):
        fig, ax = plt.subplots()
        ax.set_xlim(0, 600)
        ax.set_ylim(0, 400)

        for obstacle in self.obstacles:
            ax.add_patch(plt.Rectangle((obstacle[0], obstacle[1]), obstacle[2] - obstacle[0], obstacle[3] - obstacle[1], color='gray'))

        for node in self.nodes:
            if node.parent:
                ax.plot([node.x, node.parent.x], [node.y, node.parent.y], color='blue')

        ax.plot([node[0] for node in path], [node[1] for node in path], color='red')
        plt.plot(self.start.x, self.start.y, 'go')
        plt.plot(self.goal.x, self.goal.y, 'ro')
        plt.show()

# 定义障碍物
obstacles = [(100, 100, 200, 200), (300, 300, 400, 400)]
# 初始化 RRT* 算法
rrt_star = RRTStar(start=(50, 50), goal=(550, 350), obstacles=obstacles)
# 扩展树
rrt_star.expand_tree()
# 回溯路径
path = rrt_star.backtrack_path()
# 绘制路径和障碍物
rrt_star.plot(path)

