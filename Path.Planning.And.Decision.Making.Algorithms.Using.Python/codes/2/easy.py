import heapq
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Microsoft YaHei'# 或其他支持特殊字符的字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
class Node:
    def __init__(self, x, y, parent=None, g=0, h=0, speed=1):
        self.x = x
        self.y = y
        self.parent = parent
        self.g = g  # 到达该节点的成本
        self.h = h  # 到达目标的启发式成本
        self.speed = speed  # 该节点的速度限制

    def f(self):
        return self.g + self.h

    def __lt__(self, other):
        return self.f() < other.f()


class VehicleNode(Node):
    def __init__(self, x, y, heading=0, parent=None, g=0, h=0, speed=1):
        super().__init__(x, y, parent, g, h, speed)
        self.heading = heading  # 车辆朝向（0-359度）
        self.lane_id = self._get_lane_id(x, y)  # 车道识别

    def _get_lane_id(self, x, y):
        # 根据坐标判断车道（1-4表示不同车道）
        if 0 <= y <= 2:
            return 1
        elif 3 <= y <= 5:
            return 2
        elif 6 <= y <= 8:
            return 3
        else:
            return 4

    def steering_cost(self, next_node):
        # 转向成本计算（降低权重，使转向更容易被接受）
        angle_diff = abs(self.heading - next_node.heading)
        return min(angle_diff, 360 - angle_diff) * 0.05  # 降低转向成本权重


class TrafficLight:
    def __init__(self, x, y, cycle=10, green_time=5):
        self.x = x
        self.y = y
        self.cycle = cycle  # 红绿灯周期（秒）
        self.green_time = green_time  # 绿灯时长

    def is_green(self, current_time):
        # 判断当前时间是否为绿灯
        phase = current_time % self.cycle
        return phase < self.green_time


def heuristic(node, goal):
    # 改进启发式函数：降低车道惩罚，使路径更容易规划
    lane_penalty = 0.2 * abs(node.lane_id - goal.lane_id)  # 降低车道惩罚
    return (abs(node.x - goal.x) + abs(node.y - goal.y)) + lane_penalty


def astar_autodrive(start, goal, grid, speeds, traffic_lights):
    open_list = []
    closed_set = set()
    # 记录每个节点的最佳g值，用于更新更优路径
    g_values = {}

    # 初始化起点
    heapq.heappush(open_list, start)
    g_values[(start.x, start.y, start.heading)] = start.g

    while open_list:
        current_node = heapq.heappop(open_list)
        current_key = (current_node.x, current_node.y, current_node.heading)

        # 检查是否到达目标
        if (abs(current_node.x - goal.x) <= 1 and
                abs(current_node.y - goal.y) <= 1):  # 扩大目标区域范围
            path = []
            while current_node:
                path.append((current_node.x, current_node.y, current_node.heading))
                current_node = current_node.parent
            return path[::-1]

        # 如果已经处理过更优路径，跳过
        if current_key in closed_set and g_values.get(current_key, float('inf')) < current_node.g:
            continue

        closed_set.add(current_key)

        # 可能的行驶方向（增加更多方向选择）
        directions = [
            (1, 0, 0),  # 直行（x+1）
            (1, 1, 45),  # 右前方
            (0, 1, 90),  # 右拐
            (1, -1, 315),  # 左前方
            (0, -1, 270),  # 左拐
            (2, 0, 0),  # 直行两步（允许更快前进）
            (2, 1, 22),  # 小角度右前方
            (2, -1, 338)  # 小角度左前方
        ]

        # 计算当前时间（基于g值估算）
        current_time = int(current_node.g * 10)  # 简单时间估算

        for dx, dy, heading in directions:
            new_x, new_y = current_node.x + dx, current_node.y + dy
            new_time = current_time + 1

            # 检查是否在网格范围内
            if not (0 <= new_x < len(grid) and 0 <= new_y < len(grid[0])):
                continue

            # 检查是否是障碍物
            if grid[new_x][new_y] == 1:
                continue

            # 检查交通灯（允许等待红绿灯，而不是直接跳过）
            light_wait_time = 0
            for light in traffic_lights:
                if new_x == light.x and new_y == light.y:
                    # 如果是红灯，计算需要等待的时间
                    while not light.is_green(new_time + light_wait_time):
                        light_wait_time += 1
                        if light_wait_time > light.cycle:  # 避免无限等待
                            break

            # 车道线约束（允许在特定位置穿越，如路口）
            if (new_y == 5 or new_y == 11) and dx != 0:
                # 允许在x=2的路口位置穿越车道线
                if current_node.x != 2:
                    continue

            # 计算新节点的成本
            speed = speeds[new_x][new_y] if speeds[new_x][new_y] > 0 else 1
            movement_cost = (abs(dx) + abs(dy)) / speed  # 基于移动距离的成本
            wait_cost = light_wait_time * 0.1  # 等待成本（较小的惩罚）
            steering_cost = current_node.steering_cost(VehicleNode(new_x, new_y, heading))

            new_g = current_node.g + movement_cost + wait_cost + steering_cost
            new_node = VehicleNode(
                new_x, new_y, heading, current_node,
                new_g,
                heuristic(VehicleNode(new_x, new_y, heading), goal),
                speed
            )

            new_key = (new_x, new_y, heading)
            # 如果找到更优路径，更新并加入开放列表
            if new_key not in g_values or new_g < g_values.get(new_key, float('inf')):
                g_values[new_key] = new_g
                heapq.heappush(open_list, new_node)

    return None


def visualize_traffic_path(grid, path, traffic_lights):
    grid = np.array(grid)
    # 标记车道线
    for i in range(len(grid)):
        grid[i][5] = 3  # 双黄线
        grid[i][11] = 3
    # 标记路径和交通灯
    if path:
        for x, y, _ in path:
            grid[x][y] = 2
    for light in traffic_lights:
        grid[light.x][light.y] = 4 if light.is_green(0) else 5  # 绿灯4，红灯5
    plt.imshow(grid, cmap='RdBu', interpolation='nearest')
    plt.colorbar(ticks=[0, 1, 2, 3, 4, 5],
                 label='0:道路 1:障碍物 2:路径 3:车道线 4:绿灯 5:红灯')
    plt.title('Autonomous Driving Path (A*)')
    plt.show()


def main():
    # 自动驾驶场景网格（模拟城市道路）
    grid = [
        [0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 3, 0, 0, 0],
        [0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 3, 0, 0, 0],
        [0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 3, 0, 0, 0],  # 这一行是路口，允许穿越车道线
        [0, 0, 0, 0, 0, 3, 1, 1, 1, 1, 1, 3, 0, 0, 0],  # 障碍物（建筑）
        [0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 3, 0, 0, 0],
        [0, 0, 0, 0, 0, 3, 0, 0, 0, 0, 0, 3, 0, 0, 0],
    ]

    # 道路速度限制（主干道更快）
    speeds = [
        [2, 2, 2, 3, 3, 0, 3, 3, 2, 2, 2, 0, 2, 2, 2],
        [2, 2, 2, 3, 3, 0, 3, 3, 2, 2, 2, 0, 2, 2, 2],
        [2, 2, 2, 3, 3, 0, 3, 3, 2, 2, 2, 0, 2, 2, 2],
        [2, 2, 2, 3, 3, 0, 0, 0, 0, 0, 0, 0, 2, 2, 2],
        [2, 2, 2, 3, 3, 0, 3, 3, 2, 2, 2, 0, 2, 2, 2],
        [2, 2, 2, 3, 3, 0, 3, 3, 2, 2, 2, 0, 2, 2, 2],
    ]

    # 交通灯设置
    traffic_lights = [
        TrafficLight(2, 4, cycle=15, green_time=8),  # 路口1
        TrafficLight(2, 7, cycle=15, green_time=7)  # 路口2
    ]

    # 调整起点和终点位置，确保可达性
    start_node = VehicleNode(1, 2, 0)  # 起点及初始朝向（0度=向东）
    goal_node = VehicleNode(4, 12, 0)

    path = astar_autodrive(start_node, goal_node, grid, speeds, traffic_lights)
    if path:
        print("Driving Path:", [(x, y) for x, y, _ in path])
        visualize_traffic_path(grid, path, traffic_lights)
    else:
        print("No valid path found.")
        # 可视化网格帮助调试
        visualize_traffic_path(grid, None, traffic_lights)


if __name__ == "__main__":
    main()
