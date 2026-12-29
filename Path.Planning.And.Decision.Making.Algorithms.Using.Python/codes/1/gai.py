import heapq
import time

def dijkstra(graph, start):
    distances = {node: float('inf') for node in graph}  # 初始化距离为无穷大
    distances[start] = 0  # 设置起始节点距离为0
    pq = [(0, start)]  # 使用优先队列存储节点和距离元组
    while pq:
        current_distance, current_node = heapq.heappop(pq)  # 弹出当前距离最小的节点
        if current_distance > distances[current_node]:  # 如果当前距离大于已知最短距离，跳过
            continue
        for neighbor, weight in graph[current_node]:  # 遍历当前节点的邻居节点
            distance = current_distance + weight  # 计算新的距离
            if distance < distances[neighbor]:  # 如果新的距离更短
                distances[neighbor] = distance  # 更新距离
                heapq.heappush(pq, (distance, neighbor))  # 将新的距离和邻居节点压入优先队列
    return distances  # 返回所有节点的最短距离字典

def dijkstra_no_pq(graph, start):
    distances = {node: float('inf') for node in graph}  # 初始化距离为无穷大
    distances[start] = 0  # 设置起始节点距离为0
    visited = set()  # 创建空集合来存放已访问过的节点
    while len(visited) < len(graph):  # 当访问的节点数量小于图中的节点数量时循环
        current_node = min((node for node in graph if node not in visited), key=lambda x: distances[x])  # 找到未访问节点中距离最小的节点
        visited.add(current_node)  # 将当前节点标记为已访问
        for neighbor, weight in graph[current_node]:  # 遍历当前节点的邻居节点
            distance = distances[current_node] + weight  # 计算新的距离
            if distance < distances[neighbor]:  # 如果新的距离更短
                distances[neighbor] = distance  # 更新距离
    return distances  # 返回所有节点的最短距离字典

def generate_large_graph(size):
    graph = {}
    # 创建所有节点
    for i in range(size):
        for j in range(size):
            graph[(i, j)] = []
    # 添加每个节点的邻居
    for i in range(size):
        for j in range(size):
            if i > 0:
                graph[(i, j)].append(((i-1, j), 1))
            if i < size - 1:
                graph[(i, j)].append(((i+1, j), 1))
            if j > 0:
                graph[(i, j)].append(((i, j-1), 1))
            if j < size - 1:
                graph[(i, j)].append(((i, j+1), 1))
    return graph

# 生成一个大规模的道路网络图
graph_size = 100
large_graph = generate_large_graph(graph_size)

# 定义起始位置和目标位置
start_position = (0, 0)
end_position = (graph_size - 1, graph_size - 1)

# 使用优先队列优化的Dijkstra算法计算最短路径
start_time_pq = time.time()
shortest_path_pq = dijkstra(large_graph, start_position)
end_time_pq = time.time()
print("优先队列优化Dijkstra算法耗时：", end_time_pq - start_time_pq, "秒")

# 使用普通的Dijkstra算法计算最短路径（不使用优先队列）
start_time_no_pq = time.time()
shortest_path_no_pq = dijkstra_no_pq(large_graph, start_position)
end_time_no_pq = time.time()
print("不使用优先队列的Dijkstra算法耗时：", end_time_no_pq - start_time_no_pq, "秒")

