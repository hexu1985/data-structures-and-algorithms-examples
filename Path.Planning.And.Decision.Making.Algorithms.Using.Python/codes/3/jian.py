import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['SimHei']  # 设置中文显示
plt.rcParams['axes.unicode_minus'] = False  # 解决负号'-'显示为方块的问题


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
        predecessors = [-1] * self.V

        # 松弛所有边 V-1 次
        for _ in range(self.V - 1):
            for edge in self.edges:
                if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[
                    edge.destination]:
                    distance[edge.destination] = distance[edge.source] + edge.weight
                    predecessors[edge.destination] = edge.source

        # 检查是否存在负权回路
        for edge in self.edges:
            if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[
                edge.destination]:
                return True, distance, predecessors

        return False, distance, predecessors

    def visualize_graph(self, start, distance, predecessors):
        plt.figure(figsize=(10, 6))

        # 将蓝色线条改为浅灰色
        for edge in self.edges:
            plt.arrow(edge.source, 0, edge.destination - edge.source, edge.weight, head_width=0.1, head_length=0.1,
                      fc='#D3D3D3', ec='#D3D3D3')  # 使用浅灰色（#D3D3D3）

        plt.scatter(start, 0, color='red', label='起点', zorder=5)
        plt.title("道路网络图")
        plt.xlabel("节点")
        plt.ylabel("路程时间")
        plt.xticks(range(self.V))
        plt.grid(True)

        # 绘制最短路径
        for i in range(self.V):
            if predecessors[i] != -1:
                plt.plot([predecessors[i], i], [0, distance[i]], 'r-', linewidth=2, alpha=0.7)

        plt.legend()
        plt.show()


# 示例用法
if __name__ == "__main__":
    graph = Graph(5)
    graph.add_edge(0, 1, 5)  # 路口A到B，需要5分钟
    graph.add_edge(0, 2, 10)  # 路口A到C，需要10分钟
    graph.add_edge(1, 2, 3)  # 路口B到C，需要3分钟
    graph.add_edge(1, 3, 9)  # 路口B到D，需要9分钟
    graph.add_edge(2, 3, 2)  # 路口C到D，需要2分钟
    graph.add_edge(3, 4, 6)  # 路口D到E，需要6分钟

    # 运行Bellman-Ford算法检测负权回路
    has_negative_cycle, distance, predecessors = graph.bellman_ford(0)

    # 可视化图形
    graph.visualize_graph(0, distance, predecessors)
