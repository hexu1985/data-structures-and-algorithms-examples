import matplotlib.pyplot as plt
import matplotlib.font_manager as fm
import networkx as nx


class Edge:
    def __init__(self, source, destination, weight):
        self.source = source
        self.destination = destination
        self.weight = weight


class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.edges = []
        self.graph = nx.DiGraph()  # 使用networkx库来管理图

    def add_edge(self, source, destination, weight):
        self.edges.append(Edge(source, destination, weight))
        self.graph.add_edge(source, destination, weight=weight)

    def bellman_ford(self, start, end):
        distance = [float("inf")] * self.V
        distance[start] = 0
        predecessors = [-1] * self.V

        # 松弛所有边 V-1 次
        for _ in range(self.V - 1):
            for edge in self.edges:
                if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[edge.destination]:
                    distance[edge.destination] = distance[edge.source] + edge.weight
                    predecessors[edge.destination] = edge.source

        # 检查是否存在负权边循环
        for edge in self.edges:
            if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[edge.destination]:
                print("检测到负权边循环。无法找到最短路径。")
                return None

        # 构造最佳路径
        path = [end]
        while predecessors[path[-1]] != -1:
            path.append(predecessors[path[-1]])
        path.reverse()

        # 返回从起点到终点的最短路径距离和路径
        return distance[end], path

    def visualize_graph(self, start, end, shortest_path=None):
        plt.figure(figsize=(12, 8))

        # 设置中文字体
        plt.rcParams['font.sans-serif'] = ['SimHei']
        plt.rcParams['axes.unicode_minus'] = False

        pos = nx.spring_layout(self.graph)  # 使用spring布局
        nx.draw(self.graph, pos, with_labels=True, node_size=500, node_color='skyblue', font_size=12,
                font_weight='bold', arrows=True)
        labels = nx.get_edge_attributes(self.graph, 'weight')
        nx.draw_networkx_edge_labels(self.graph, pos, edge_labels=labels)

        # 绘制起点和终点
        nx.draw_networkx_nodes(self.graph, pos, nodelist=[start], node_color='lightgrey', node_size=600, label='起点')
        nx.draw_networkx_nodes(self.graph, pos, nodelist=[end], node_color='darkred', node_size=600, label='终点')

        # 绘制最佳路径
        if shortest_path:
            path_edges = list(zip(shortest_path, shortest_path[1:]))
            nx.draw_networkx_edges(self.graph, pos, edgelist=path_edges, width=2.5, alpha=0.6, edge_color='r')

        plt.title("道路网络图")
        plt.legend()
        plt.show()


# 示例用法
if __name__ == "__main__":
    # 构建道路网络图
    graph = Graph(5)
    graph.add_edge(0, 1, 5)  # A到B的道路，需要5分钟
    graph.add_edge(0, 2, 10)  # A到C的道路，需要10分钟
    graph.add_edge(1, 2, 3)   # B到C的道路，需要3分钟
    graph.add_edge(1, 3, 9)   # B到D的道路，需要9分钟
    graph.add_edge(2, 3, 2)   # C到D的道路，需要2分钟
    graph.add_edge(3, 4, 6)   # D到E的道路，需要6分钟

    # 可视化道路网络图
    graph.visualize_graph(0, 4)

    # 寻找从A到E的最短路径
    shortest_time, shortest_path = graph.bellman_ford(0, 4)
    if shortest_time is not None:
        print(f"最短时间为 {shortest_time} 分钟。")
        print(f"最佳路径为 {shortest_path}")
        # 可视化最佳路径
        graph.visualize_graph(0, 4, shortest_path)
