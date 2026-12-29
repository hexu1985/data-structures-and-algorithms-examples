import matplotlib.pyplot as plt
import networkx as nx  # 引入networkx增强图形绘制能力

plt.rcParams['font.family'] = 'Microsoft YaHei'# 或其他支持特殊字符的字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
class Edge:
    def __init__(self, source, destination, weight, road_name="无名路"):
        self.source = source
        self.destination = destination
        self.weight = weight  # 可正可负（负数表示下坡等有利路段）
        self.road_name = road_name  # 新增道路名称，增强场景感


class Graph:
    def __init__(self, vertices, city_names=None):
        self.V = vertices
        self.edges = []
        self.city_names = city_names if city_names else [f"城市{i}" for i in range(vertices)]  # 城市命名

    def add_edge(self, source, destination, weight, road_name="无名路"):
        self.edges.append(Edge(source, destination, weight, road_name))

    def bellman_ford(self, start, target=None):
        # 初始化距离和路径记录
        distance = [float("inf")] * self.V
        distance[start] = 0
        parent = [-1] * self.V  # 记录路径前驱节点

        # 松弛所有边 V-1 次
        for _ in range(self.V - 1):
            updated = False
            for edge in self.edges:
                if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[
                    edge.destination]:
                    distance[edge.destination] = distance[edge.source] + edge.weight
                    parent[edge.destination] = edge.source
                    updated = True
            if not updated:  # 提前收敛优化
                break

        # 检查负权回路
        has_negative_cycle = False
        for edge in self.edges:
            if distance[edge.source] != float("inf") and distance[edge.source] + edge.weight < distance[
                edge.destination]:
                has_negative_cycle = True
                print("⚠️ 警告：图中存在负权回路，可能导致路径长度无限缩短！")
                break

        # 输出结果
        print(f"\n从起点 {self.city_names[start]} 出发的最短路径：")
        for i in range(self.V):
            if distance[i] != float("inf"):
                path = self._get_path(parent, start, i)
                path_cities = [self.city_names[node] for node in path]
                print(f"到 {self.city_names[i]}：距离={distance[i]:.1f}，路径：{' -> '.join(path_cities)}")
            else:
                print(f"到 {self.city_names[i]}：无可达路径")

        # 可视化
        self.plot_graph(start, distance, parent, target, has_negative_cycle)
        return distance, parent, has_negative_cycle

    def _get_path(self, parent, start, end):
        # 回溯获取路径
        path = []
        current = end
        while current != -1:
            path.append(current)
            if current == start:
                break
            current = parent[current]
        return path[::-1]  # 反转得到正序路径

    def plot_graph(self, start, distance, parent, target, has_negative_cycle):
        G = nx.DiGraph()  # 有向图

        # 添加节点和边
        for i in range(self.V):
            G.add_node(i, label=f"{self.city_names[i]}\n(距离:{distance[i]})")

        for edge in self.edges:
            G.add_edge(edge.source, edge.destination,
                       weight=edge.weight,
                       label=f"{edge.road_name}({edge.weight})")

        # 布局设置
        pos = nx.spring_layout(G, seed=42)  # 固定布局种子，保证图形稳定

        # 绘制基础图形
        nx.draw_networkx_nodes(G, pos, node_size=800, node_color="lightblue")
        nx.draw_networkx_labels(G, pos, nx.get_node_attributes(G, "label"), font_size=10)

        # 绘制所有边（非最短路径）
        nx.draw_networkx_edges(G, pos, edgelist=[(e.source, e.destination) for e in self.edges],
                               arrowstyle="->", style="dashed", alpha=0.5)
        nx.draw_networkx_edge_labels(G, pos,
                                     edge_labels={(e.source, e.destination): e.road_name for e in self.edges},
                                     font_size=8)

        # 突出显示最短路径
        for i in range(self.V):
            if distance[i] != float("inf") and i != start:
                path = self._get_path(parent, start, i)
                path_edges = [(path[j], path[j + 1]) for j in range(len(path) - 1)]
                nx.draw_networkx_edges(G, pos, edgelist=path_edges,
                                       arrowstyle="->", width=2, edge_color="red")

        # 标记起点和目标点
        nx.draw_networkx_nodes(G, pos, nodelist=[start], node_size=1000, node_color="green")
        if target is not None and distance[target] != float("inf"):
            nx.draw_networkx_nodes(G, pos, nodelist=[target], node_size=1000, node_color="orange")

        # 标题和显示
        title = f"城市道路最短路径可视化（起点：{self.city_names[start]}）"
        if has_negative_cycle:
            title += " ⚠️ 含负权回路"
        plt.title(title)
        plt.axis("off")
        plt.tight_layout()
        plt.show()


# 示例用法
if __name__ == "__main__":
    # 城市名称映射
    city_names = ["北京", "天津", "石家庄", "济南", "太原"]

    # 创建图（5个城市）
    graph = Graph(5, city_names)
    # 添加带道路名称的边（权重可正可负）
    graph.add_edge(0, 1, 4, "京塘高速")  # 北京到天津
    graph.add_edge(0, 2, 2, "京石高速")  # 北京到石家庄
    graph.add_edge(1, 3, 3, "津济高速")  # 天津到济南
    graph.add_edge(2, 1, -1, "石津快速路")  # 石家庄到天津（下坡，负权重）
    graph.add_edge(2, 3, 5, "石济高速")  # 石家庄到济南
    graph.add_edge(3, 4, 2, "济太高速")  # 济南到太原
    graph.add_edge(4, 2, -3, "太石山道")  # 太原到石家庄（陡坡下坡，负权重）

    # 用户交互
    start_city = 0  # 起点设为北京
    target_city = int(input(f"请输入目标城市编号(0-{len(city_names) - 1}，对应{city_names})："))
    graph.bellman_ford(start_city, target_city)