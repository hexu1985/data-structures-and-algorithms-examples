import heapq

# 定义迷宫的大小
ROW = 5
COL = 5

# 定义节点类
class Node:
    def __init__(self, x, y, distance, heuristic):
        self.x = x  # 节点坐标 x
        self.y = y  # 节点坐标 y
        self.distance = distance  # 起点到当前节点的距离
        self.heuristic = heuristic  # 启发式值

    # 重载小于运算符，用于优先队列的排序
    def __lt__(self, other):
        return (self.distance + self.heuristic) < (other.distance + other.heuristic)

# 定义最佳优先搜索算法
def best_first_search(maze, startX, startY, endX, endY):
    # 定义四个方向的移动偏移量
    dx = [-1, 1, 0, 0]
    dy = [0, 0, -1, 1]

    # 定义优先队列，用于节点扩展
    pq = []
    heapq.heappush(pq, Node(startX, startY, 0, abs(endX - startX) + abs(endY - startY)))

    # 创建一个二维数组，用于记录节点是否被访问过
    visited = [[False for _ in range(COL)] for _ in range(ROW)]

    while pq:
        # 取出当前优先级最高的节点
        current = heapq.heappop(pq)
        x, y, distance = current.x, current.y, current.distance

        # 到达终点，返回距离
        if x == endX and y == endY:
            return distance

        # 将当前节点标记为已访问
        visited[x][y] = True

        # 在四个方向上尝试扩展节点
        for i in range(4):
            nx, ny = x + dx[i], y + dy[i]

            # 如果新节点在迷宫范围内且未被访问过且可通行，则加入优先队列
            if 0 <= nx < ROW and 0 <= ny < COL and not visited[nx][ny] and maze[nx][ny] == 0:
                heapq.heappush(pq, Node(nx, ny, distance + 1, abs(endX - nx) + abs(endY - ny)))

    # 没有找到路径，返回 -1
    return -1

def main():
    maze = [
        [0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 1, 0]
    ]

    startX, startY = 0, 0
    endX, endY = 4, 4

    distance = best_first_search(maze, startX, startY, endX, endY)

    if distance == -1:
        print("No path found.")
    else:
        print("Shortest distance from start to end:", distance)

if __name__ == "__main__":
    main()
