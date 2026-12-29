import math
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from sys import maxsize
import random
import time
from matplotlib.patches import Circle
import os

# 设置中文显示
plt.rcParams['font.family'] = 'Microsoft YaHei'# 或其他支持特殊字符的字体
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.switch_backend('TkAgg')  # 强制使用TkAgg后端


class State(object):
    """状态类，表示地图上的每个点"""

    def __init__(self, x, y):
        self.x = x  # x坐标
        self.y = y  # y坐标
        self.parent = None  # 父节点
        self.state = "."  # 状态：S(起点), .(空白), #(障碍物), E(终点), * (路径)
        self.t = "new"  # 节点状态：new, open, close
        self.h = 0  # 启发式距离
        self.k = 0  # k值，用于D*算法

    def cost(self, state):
        """计算到另一个状态的代价"""
        if self.state == "#" or state.state == "#":
            return maxsize  # 存在障碍物时，代价无穷大

        # 考虑对角线移动的代价更高
        if abs(self.x - state.x) + abs(self.y - state.y) == 1:
            return 1.0  # 上下左右移动
        else:
            return math.sqrt(2)  # 对角线移动

    def set_state(self, state):
        """设置节点状态"""
        if state not in ["S", ".", "#", "E", "*", "+", "?"]:
            return
        self.state = state

    def __eq__(self, other):
        return isinstance(other, State) and self.x == other.x and self.y == other.y

    def __hash__(self):
        return hash((self.x, self.y))


class DynamicObstacle(object):
    """动态障碍物类，模拟移动的障碍物"""

    def __init__(self, x, y, speed=1.0, direction=None):
        self.x = x  # 当前x坐标
        self.y = y  # 当前y坐标
        self.speed = speed  # 移动速度
        self.direction = direction or random.choice([(0, 1), (1, 0), (0, -1), (-1, 0),
                                                     (1, 1), (1, -1), (-1, 1), (-1, -1)])  # 移动方向
        self.path = [(x, y)]  # 移动路径记录

    def move(self, map_rows, map_cols, avoid_obstacles=True, static_obstacles=None):
        """移动障碍物"""
        static_obstacles = static_obstacles or set()

        # 随机改变方向的概率
        if random.random() < 0.2:
            self.direction = random.choice([(0, 1), (1, 0), (0, -1), (-1, 0),
                                            (1, 1), (1, -1), (-1, 1), (-1, -1)])

        # 计算新位置
        new_x = self.x + self.direction[0] * self.speed
        new_y = self.y + self.direction[1] * self.speed

        # 确保在地图范围内
        new_x = max(0, min(new_x, map_rows - 1))
        new_y = max(0, min(new_y, map_cols - 1))

        # 如果需要避障且新位置是静态障碍物，则调整方向
        if avoid_obstacles and (int(new_x), int(new_y)) in static_obstacles:
            # 尝试其他方向
            directions = [(0, 1), (1, 0), (0, -1), (-1, 0),
                          (1, 1), (1, -1), (-1, 1), (-1, -1)]
            random.shuffle(directions)
            for dir in directions:
                temp_x = self.x + dir[0] * self.speed
                temp_y = self.y + dir[1] * self.speed
                if 0 <= temp_x < map_rows and 0 <= temp_y < map_cols:
                    if (int(temp_x), int(temp_y)) not in static_obstacles:
                        self.direction = dir
                        new_x = temp_x
                        new_y = temp_y
                        break

        self.x = new_x
        self.y = new_y
        self.path.append((self.x, self.y))

        return int(self.x), int(self.y)


class Map(object):
    """地图类，管理地图状态和障碍物"""

    def __init__(self, row, col):
        self.row = row  # 行数
        self.col = col  # 列数
        self.map = self.init_map()  # 初始化地图
        self.static_obstacles = set()  # 静态障碍物集合
        self.dynamic_obstacles = []  # 动态障碍物列表
        self.fig, self.ax = plt.subplots(figsize=(10, 10))  # 绘图对象
        self.artists = []  # 存储当前帧的所有艺术家对象

    def init_map(self):
        """初始化地图"""
        map_list = []
        for i in range(self.row):
            tmp = []
            for j in range(self.col):
                tmp.append(State(i, j))
            map_list.append(tmp)
        return map_list

    def print_map(self):
        """打印地图"""
        for i in range(self.row):
            tmp = ""
            for j in range(self.col):
                tmp += self.map[i][j].state + " "
            print(tmp)

    def get_neighbors(self, state, allow_diagonal=True):
        """获取一个点的邻域点"""
        state_list = []
        steps = [-1, 0, 1]

        for i in steps:
            for j in steps:
                if i == 0 and j == 0:
                    continue  # 跳过自身
                if not allow_diagonal and abs(i) + abs(j) > 1:
                    continue  # 不允许对角线移动

                # 检查边界
                if 0 <= state.x + i < self.row and 0 <= state.y + j < self.col:
                    state_list.append(self.map[state.x + i][state.y + j])

        return state_list

    def set_static_obstacle(self, point_list):
        """设置静态障碍物"""
        for x, y in point_list:
            if 0 <= x < self.row and 0 <= y < self.col:
                self.map[x][y].set_state("#")
                self.static_obstacles.add((x, y))

    def add_dynamic_obstacle(self, obstacle):
        """添加动态障碍物"""
        self.dynamic_obstacles.append(obstacle)
        x, y = int(obstacle.x), int(obstacle.y)
        if 0 <= x < self.row and 0 <= y < self.col:
            self.map[x][y].set_state("#")

    def update_dynamic_obstacles(self):
        """更新动态障碍物位置"""
        # 先清除旧位置的标记
        for obs in self.dynamic_obstacles:
            # 检查路径长度，确保有至少两个点才访问[-2]
            if len(obs.path) >= 2:
                x, y = int(obs.path[-2][0]), int(obs.path[-2][1])
                if 0 <= x < self.row and 0 <= y < self.col and (x, y) not in self.static_obstacles:
                    self.map[x][y].set_state(".")

        # 移动障碍物并更新新位置
        updated_positions = []
        for obs in self.dynamic_obstacles:
            x, y = obs.move(self.row, self.col, static_obstacles=self.static_obstacles)
            updated_positions.append((x, y))
            if 0 <= x < self.row and 0 <= y < self.col:
                self.map[x][y].set_state("#")

        return updated_positions

    def is_obstacle(self, x, y):
        """检查是否为障碍物"""
        if not (0 <= x < self.row and 0 <= y < self.col):
            return True  # 超出边界视为障碍物
        return self.map[x][y].state == "#"

    def clear_artists(self):
        """清除当前所有艺术家对象"""
        for artist in self.artists:
            try:
                artist.remove()
            except:
                pass
        self.artists = []

    def draw_frame(self, robot_pos, path, explored, title="路径规划"):
        """绘制当前帧，更新艺术家对象列表"""
        # 清除之前的所有艺术家
        self.clear_artists()

        # 确保轴对象存在
        if self.ax is None:
            self.fig, self.ax = plt.subplots(figsize=(10, 10))

        # 清除当前轴的内容
        self.ax.clear()
        self.ax.set_title(title)
        self.ax.set_xlim(-1, self.col)
        self.ax.set_ylim(-1, self.row)
        self.ax.set_aspect('equal')

        # 绘制网格
        for i in range(self.row + 1):
            line = self.ax.axhline(i, color='gray', linestyle='-', alpha=0.3)
            self.artists.append(line)
        for j in range(self.col + 1):
            line = self.ax.axvline(j, color='gray', linestyle='-', alpha=0.3)
            self.artists.append(line)

        # 绘制静态障碍物
        for x, y in self.static_obstacles:
            rect = plt.Rectangle((y, x), 1, 1, color='black')
            self.ax.add_patch(rect)
            self.artists.append(rect)

        # 绘制动态障碍物（带方向指示）
        for obs in self.dynamic_obstacles:
            x, y = int(obs.x), int(obs.y)
            rect = plt.Rectangle((y, x), 1, 1, color='red')
            self.ax.add_patch(rect)
            self.artists.append(rect)

            # 绘制方向箭头
            dx, dy = obs.direction
            arrow = self.ax.arrow(y + 0.5, x + 0.5, dy * 0.3, dx * 0.3,
                                  head_width=0.2, head_length=0.2, fc='yellow', ec='yellow')
            self.artists.append(arrow)

        # 绘制已探索区域
        for state in explored:
            if state.state not in ["S", "E", "#"]:
                circle = plt.Circle((state.y + 0.5, state.x + 0.5), 0.3,
                                    color='lightblue', alpha=0.5)
                self.ax.add_patch(circle)
                self.artists.append(circle)

        # 绘制路径
        for i in range(len(path) - 1):
            x1, y1 = path[i].x + 0.5, path[i].y + 0.5
            x2, y2 = path[i + 1].x + 0.5, path[i + 1].y + 0.5
            line, = self.ax.plot([y1, y2], [x1, x2], 'green', linewidth=2)
            self.artists.append(line)

        # 绘制起点和终点
        for i in range(self.row):
            for j in range(self.col):
                if self.map[i][j].state == "S":
                    circle = plt.Circle((j + 0.5, i + 0.5), 0.4, color='blue')
                    self.ax.add_patch(circle)
                    self.artists.append(circle)
                elif self.map[i][j].state == "E":
                    circle = plt.Circle((j + 0.5, i + 0.5), 0.4, color='purple')
                    self.ax.add_patch(circle)
                    self.artists.append(circle)

        # 绘制机器人
        if robot_pos:
            circle = plt.Circle((robot_pos.y + 0.5, robot_pos.x + 0.5),
                                0.4, color='orange')
            self.ax.add_patch(circle)
            self.artists.append(circle)

        plt.tight_layout()
        return self.artists  # 返回当前帧的所有艺术家对象


class Dstar(object):
    """D*算法类，实现动态路径规划"""

    def __init__(self, maps):
        self.map = maps  # 地图对象
        self.open_list = set()  # 开放列表
        self.explored = set()  # 已探索的节点
        self.animation_frames = []  # 动画帧数据
        self.current_frame = 0  # 当前帧索引

    def process_state(self):
        """D*算法的主要处理过程"""
        x = self.min_state()  # 获取open list中k值最小的节点
        if x is None:
            return -1  # 没有可处理的节点

        k_old = self.get_kmin()  # 获取最小k值
        self.remove(x)  # 从open list中移除

        # 将处理过的节点加入已探索集合
        self.explored.add(x)

        # 三种情况处理
        if k_old < x.h:
            # 情况1：发现了一条到x的更优路径
            for y in self.map.get_neighbors(x):
                if y.h <= k_old and x.h > y.h + x.cost(y):
                    x.parent = y
                    x.h = y.h + x.cost(y)

        elif k_old == x.h:
            # 情况2：x的状态是准确的，处理其邻居
            for y in self.map.get_neighbors(x):
                if y.t == "new" or (y.parent == x and y.h != x.h + x.cost(y)) or \
                        (y.parent != x and y.h > x.h + x.cost(y)):
                    y.parent = x
                    self.insert(y, x.h + x.cost(y))

        else:
            # 情况3：x的h值需要更新
            for y in self.map.get_neighbors(x):
                if y.t == "new" or (y.parent == x and y.h != x.h + x.cost(y)):
                    y.parent = x
                    self.insert(y, x.h + x.cost(y))
                else:
                    if y.parent != x and y.h > x.h + x.cost(y):
                        self.insert(x, x.h)
                    else:
                        if y.parent != x and x.h > y.h + x.cost(y) and y.t == "close" and y.h > k_old:
                            self.insert(y, y.h)

        return self.get_kmin()

    def min_state(self):
        """获取open list中k值最小的节点"""
        if not self.open_list:
            return None
        return min(self.open_list, key=lambda x: x.k)

    def get_kmin(self):
        """获取open list中最小的k值"""
        if not self.open_list:
            return -1
        return min(x.k for x in self.open_list)

    def insert(self, state, h_new):
        """将节点插入open list"""
        if state.t == "new":
            state.k = h_new
        elif state.t == "open":
            state.k = min(state.k, h_new)
        elif state.t == "close":
            state.k = min(state.h, h_new)

        state.h = h_new
        state.t = "open"
        self.open_list.add(state)

    def remove(self, state):
        """将节点从open list中移除"""
        if state.t == "open":
            state.t = "close"
        self.open_list.remove(state)

    def modify_cost(self, x):
        """修改节点代价"""
        if x.t == "close":
            self.insert(x, x.parent.h + x.cost(x.parent))

    def modify(self, state):
        """当障碍物变化时，重新计算路径"""
        self.modify_cost(state)
        while True:
            k_min = self.process_state()
            if k_min >= state.h or k_min == -1:
                break

    def get_path(self, start, end):
        """获取从起点到终点的路径"""
        path = []
        current = start
        while current is not None and current != end:
            path.append(current)
            current = current.parent
            if current is None:  # 没有找到路径
                return []
        if current == end:
            path.append(end)
        return path

    def animate_frame(self, i):
        """动画帧更新函数，用于FuncAnimation"""
        # 确保图形和轴对象存在
        if self.map.fig is None or self.map.ax is None:
            self.map.fig, self.map.ax = plt.subplots(figsize=(10, 10))

        if i < len(self.animation_frames):
            # 清除之前的艺术家
            self.map.clear_artists()
            # 添加当前帧的艺术家
            for artist in self.animation_frames[i]:
                try:
                    self.map.ax.add_artist(artist)
                except:
                    pass
            return self.animation_frames[i]
        return []

    def run(self, start, end, max_steps=100, save_animation=True):
        """运行D*算法，规划路径并处理动态障碍物"""
        # 设置起点和终点状态
        start.set_state("S")
        end.set_state("E")

        # 初始化D*算法，从终点开始
        self.insert(end, 0)

        # 执行D*算法主循环
        print("正在规划初始路径...")
        while True:
            self.process_state()
            if start.t == "close":
                break

        # 获取初始路径
        path = self.get_path(start, end)
        if not path:
            print("无法找到从起点到终点的路径！")
            return

        # 记录初始帧数据
        self.animation_frames.append(
            self.map.draw_frame(start, path, self.explored, "初始路径规划")
        )

        # 模拟机器人移动和动态障碍物变化
        print("开始模拟机器人移动和动态障碍物变化...")
        current_pos = start
        step = 0
        robot_path = [start]

        while current_pos != end and step < max_steps:
            step += 1

            # 更新动态障碍物
            self.map.update_dynamic_obstacles()

            # 检查当前路径是否仍然有效
            next_pos = current_pos.parent
            path_valid = True

            if next_pos is None:
                path_valid = False
            elif self.map.is_obstacle(next_pos.x, next_pos.y):
                # 下一位置被障碍物占据，路径无效
                path_valid = False
                print(f"步骤 {step}: 检测到障碍物，重新规划路径...")

                # 重新规划路径
                self.modify(current_pos)
                new_path = self.get_path(current_pos, end)
                if not new_path:
                    print("无法找到有效路径！")
                    break
                path = new_path

            if path_valid:
                # 移动到下一个位置
                current_pos = next_pos
                robot_path.append(current_pos)
                print(f"步骤 {step}: 移动到位置 ({current_pos.x}, {current_pos.y})")

            # 记录当前帧数据
            self.animation_frames.append(
                self.map.draw_frame(current_pos, path, self.explored,
                                    f"自动驾驶路径规划 - 步骤 {step}")
            )

            # 短暂延迟，模拟实时过程
            time.sleep(0.1)

        if current_pos == end:
            print(f"成功到达终点！总步数: {step}")
        else:
            print(f"达到最大步数 {max_steps}，未到达终点")

        # 创建动画，禁用blit以避免错误
        print("正在生成动画...")
        try:
            # 确保有帧数据
            if not self.animation_frames:
                print("没有动画帧数据可显示")
                return None

            # 创建动画时禁用blit功能，解决_get_view错误
            ani = animation.FuncAnimation(
                self.map.fig,
                self.animate_frame,
                frames=len(self.animation_frames),
                interval=500,
                blit=False,  # 禁用blit
                repeat_delay=1000
            )

            # 保存动画到本地
            if save_animation:
                if not os.path.exists('animations'):
                    os.makedirs('animations')

                # 保存为GIF
                try:
                    ani.save('animations/dstar_path_planning.gif',
                             writer='pillow', fps=2)
                    print("动画已保存为: animations/dstar_path_planning.gif")
                except Exception as e:
                    print(f"保存GIF失败: {e}")

            # 强制显示动画窗口
            plt.show(block=True)
            return ani
        except Exception as e:
            print(f"创建动画时出错: {e}")
            # 显示最后一帧作为替代
            if self.animation_frames:
                print("显示最后一帧画面...")
                self.map.clear_artists()
                if self.map.ax is None:
                    self.map.fig, self.map.ax = plt.subplots(figsize=(10, 10))
                else:
                    self.map.ax.clear()
                for artist in self.animation_frames[-1]:
                    self.map.ax.add_artist(artist)
                self.map.ax.set_title("路径规划最后一帧")
                plt.show(block=True)
            return None


if __name__ == '__main__':
    # 创建地图
    map_size = 20
    m = Map(map_size, map_size)

    # 设置静态障碍物 - 模拟赛道环境
    static_obstacles = [
        # 边界障碍物
        [(0, j) for j in range(map_size)] + [(map_size - 1, j) for j in range(map_size)] +
        [(i, 0) for i in range(map_size)] + [(i, map_size - 1) for i in range(map_size)],
        # 内部障碍物 - 模拟赛道上的障碍物
        [(5, j) for j in range(3, 10)],
        [(10, j) for j in range(10, 17)],
        [(j, 5) for j in range(10, 15)],
        [(j, 15) for j in range(5, 10)]
    ]

    # 扁平化障碍物列表
    flat_obstacles = []
    for obs_group in static_obstacles:
        flat_obstacles.extend(obs_group)
    m.set_static_obstacle(flat_obstacles)

    # 添加动态障碍物 - 模拟其他车辆
    num_dynamic_obs = 5
    for _ in range(num_dynamic_obs):
        # 随机位置，但避开边界和静态障碍物
        while True:
            x = random.randint(2, map_size - 3)
            y = random.randint(2, map_size - 3)
            if (x, y) not in m.static_obstacles:
                break
        speed = random.uniform(0.5, 1.5)
        m.add_dynamic_obstacle(DynamicObstacle(x, y, speed))

    # 设置起点和终点
    start = m.map[2][2]
    end = m.map[map_size - 3][map_size - 3]

    # 运行D*算法
    dstar = Dstar(m)
    animation = dstar.run(start, end, max_steps=100)
