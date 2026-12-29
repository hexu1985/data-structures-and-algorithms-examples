import numpy as np
import matplotlib.pyplot as plt

INF = float('inf')

# 城市之间的自驾距离（邻接矩阵表示）
flightDistances = [
    [0, 100, INF, 200],   # A
    [100, 0, 150, INF],   # B
    [INF, 150, 0, 300],   # C
    [200, INF, 300, 0]    # D
]

# 城市名称
cityNames = ["A", "B", "C", "D"]

def floydWarshall():
    V = len(flightDistances)
    dist = [row[:] for row in flightDistances]

    # Floyd-Warshall算法
    for k in range(V):
        for i in range(V):
            for j in range(V):
                if dist[i][k] != INF and dist[k][j] != INF and dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]

    # 输出最短自驾距离矩阵
    print("Shortest Self-driving distances between every pair of cities:")
    for row in dist:
        for distance in row:
            print("INF" if distance == INF else distance, end=" ")
        print()

    # 输出自驾线路信息
    print("\nOptimized Self-driving routes:")
    for i in range(V):
        for j in range(i + 1, V):
            if dist[i][j] != INF:
                print(f"From {cityNames[i]} to {cityNames[j]}, distance: {dist[i][j]} km")

    # 绘制自驾线路图
    draw_flight_map(dist)

def draw_flight_map(distances):
    cities = len(distances)
    positions = np.random.rand(cities, 2)  # 随机生成城市位置
    plt.figure(figsize=(8, 6))

    # 绘制城市节点
    for i in range(cities):
        plt.plot(positions[i, 0], positions[i, 1], 'o', markersize=10, label=cityNames[i])

    # 绘制自驾线路
    for i in range(cities):
        for j in range(i + 1, cities):
            if distances[i][j] != INF:
                plt.plot([positions[i, 0], positions[j, 0]], [positions[i, 1], positions[j, 1]], 'k-')

    plt.title("Self-driving Routes between Cities")
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    floydWarshall()

if __name__ == "__main__":
    main()
