import networkx as nx
import matplotlib.pyplot as plt
plt.rcParams['font.family'] = 'Microsoft YaHei'# 或其他支持特殊字符的字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
INF = float('inf')

# 城市交叉路口（节点）
junctions = ["A", "B", "C", "D", "E"]
# 路口索引映射（方便通过名称查找索引）
junction_index = {name: idx for idx, name in enumerate(junctions)}

# 道路距离邻接矩阵（i->j的距离）
road_distances = [
    [0, 10, 5, INF, INF],  # A到其他路口的距离
    [INF, 0, 3, 2, INF],  # B到其他路口的距离
    [INF, 2, 0, 1, 7],  # C到其他路口的距离
    [INF, INF, INF, 0, 4],  # D到其他路口的距离
    [INF, INF, INF, INF, 0]  # E到其他路口的距离
]

# 交通规则限制：road_restrictions[i][j] = True 表示i->j的道路不可通行（单行道/禁止通行）
road_restrictions = [
    [False, False, False, False, False],  # A出发的道路均无限制
    [False, False, True, False, False],  # B->C禁止通行（单行道反向）
    [False, False, False, False, True],  # C->E禁止通行（禁止左转）
    [False, False, False, False, False],  # D出发的道路均无限制
    [False, False, False, False, False]  # E出发的道路均无限制
]


def floyd_warshall():
    V = len(junctions)
    # 初始化距离矩阵（深拷贝原始距离）
    dist = [row[:] for row in road_distances]
    # 初始化前驱节点矩阵（用于回溯路径）：predecessor[i][j]表示i到j的最短路径中，j的前一个节点
    predecessor = [[-1 for _ in range(V)] for _ in range(V)]
    for i in range(V):
        for j in range(V):
            if i != j and dist[i][j] != INF:
                predecessor[i][j] = i  # 直接可达的路径，前驱为起点i

    # 应用交通规则：将受限道路设为不可达（距离INF）
    for i in range(V):
        for j in range(V):
            if road_restrictions[i][j]:
                dist[i][j] = INF
                predecessor[i][j] = -1  # 受限道路无前驱

    # Floyd-Warshall核心算法：通过中间节点k松弛路径
    for k in range(V):
        for i in range(V):
            for j in range(V):
                # 若i->k和k->j均可达，且经k的路径更短，则更新
                if dist[i][k] != INF and dist[k][j] != INF and dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    predecessor[i][j] = predecessor[k][j]  # 更新前驱为k->j的前驱

    # 可视化城市道路网络
    visualize_graph(dist, predecessor)

    # 输出从起点A到其他路口的最短路径（题目要求重点）
    start = junction_index["A"]
    # 修正：用junctions[start]获取起点名称（即"A"）
    print(f"\n从起点{junctions[start]}到各路口的最短路径信息：")
    for end in range(V):
        if start == end:
            continue
        if dist[start][end] == INF:
            print(f"{junctions[start]}到{junctions[end]}：无可达路径（受交通规则限制）")
        else:
            path = get_path(predecessor, start, end)
            path_str = " -> ".join([junctions[idx] for idx in path])
            print(f"{junctions[start]}到{junctions[end]}：路径={path_str}，距离={dist[start][end]}km")


def get_path(predecessor, start, end):
    """通过前驱矩阵回溯从start到end的路径"""
    path = []
    current = end
    while current != -1:
        path.append(current)
        if current == start:
            break
        current = predecessor[start][current]
    return path[::-1]  # 反转得到正序路径


def visualize_graph(dist, predecessor):
    """可视化道路网络，突出显示从A出发的最短路径和交通限制"""
    G = nx.DiGraph()  # 有向图（符合单行道等交通规则）
    V = len(junctions)
    start = junction_index["A"]

    # 添加所有节点
    for name in junctions:
        G.add_node(name)

    # 添加所有有效道路（区分普通道路和受限道路）
    for i in range(V):
        for j in range(V):
            if i != j:
                # 受限道路（不可通行）：用灰色虚线表示
                if road_restrictions[i][j]:
                    G.add_edge(junctions[i], junctions[j], weight=road_distances[i][j], type="restricted")
                # 有效道路（可通行）：用黑色实线表示
                elif dist[i][j] != INF:
                    G.add_edge(junctions[i], junctions[j], weight=dist[i][j], type="normal")

    # 布局设置（固定布局确保可视化稳定）
    pos = nx.spring_layout(G, seed=100)

    # 绘制节点
    nx.draw_networkx_nodes(G, pos, node_size=1200, node_color="lightblue")
    nx.draw_networkx_labels(G, pos, font_size=12, font_weight="bold")

    # 绘制道路：区分受限和普通道路
    restricted_edges = [(u, v) for u, v, attr in G.edges(data=True) if attr["type"] == "restricted"]
    normal_edges = [(u, v) for u, v, attr in G.edges(data=True) if attr["type"] == "normal"]

    nx.draw_networkx_edges(G, pos, edgelist=restricted_edges,
                           arrowstyle="->", style="dashed", edge_color="gray", alpha=0.5)
    nx.draw_networkx_edges(G, pos, edgelist=normal_edges,
                           arrowstyle="->", style="solid", edge_color="black")

    # 突出显示从A出发的最短路径（用红色加粗线）
    for end in range(V):
        if start != end and dist[start][end] != INF:
            path = get_path(predecessor, start, end)
            path_edges = [(junctions[path[i]], junctions[path[i + 1]]) for i in range(len(path) - 1)]
            nx.draw_networkx_edges(G, pos, edgelist=path_edges,
                                   arrowstyle="->", width=3, edge_color="red")

    # 绘制边权重（距离）
    edge_labels = {(u, v): f"{attr['weight']}km" for u, v, attr in G.edges(data=True) if attr["type"] == "normal"}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=10)

    plt.title("城市交通网络最短路径可视化（红色为A出发的最短路径）")
    plt.axis("off")
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    floyd_warshall()