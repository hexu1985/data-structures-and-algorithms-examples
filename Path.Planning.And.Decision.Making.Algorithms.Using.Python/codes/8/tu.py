import matplotlib.pyplot as plt
import networkx as nx

# 读取坐标文件
coordinates_file = "coordinates.txt"
coordinates = {}
with open(coordinates_file, "r") as f:
    for line in f:
        city, lat, lon = line.strip().split()
        coordinates[city] = (float(lat), float(lon))

# 读取相邻关系文件
adjacencies_file = "Adjacencies.txt"
adjacencies = {}
with open(adjacencies_file, "r") as f:
    for line in f:
        cities = line.strip().split()
        adjacencies[cities[0]] = cities[1:]

# 创建无向图
G = nx.Graph()

# 添加节点和边
for city, coord in coordinates.items():
    G.add_node(city, pos=coord)
    if city in adjacencies:
        for adj_city in adjacencies[city]:
            G.add_edge(city, adj_city)

# 绘制地图
pos = nx.spring_layout(G, seed=42)  # 使用 spring layout 布局算法调整节点位置
plt.figure(figsize=(12, 10))
nx.draw_networkx_nodes(G, pos, node_size=400, node_color='skyblue', alpha=0.8)
nx.draw_networkx_edges(G, pos, edge_color='gray', width=0.5, alpha=0.5)
nx.draw_networkx_labels(G, pos, font_size=8, font_weight='bold')
plt.title('City Map')
plt.axis('off')  # 关闭坐标轴
plt.show()
