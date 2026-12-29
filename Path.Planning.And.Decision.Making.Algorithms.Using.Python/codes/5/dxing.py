#!/usr/bin python
# coding:utf-8
import math
import cv2
from sys import maxsize

NEW_OBS_STEP = 38  # 在走了多少步之后发现新障碍


class State(object):
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.parent = None
        self.state = "."
        self.t = "new"
        self.h = 0
        self.k = 0

    def cost(self, state):
        if self.state == "#" or state.state == "#" or self.state == "%" or state.state == "%":
            return maxsize
        return math.sqrt(pow(self.x - state.x, 2) + pow(self.y - state.y, 2))

    def set_state(self, state):
        # .普通格子  @ 新路径  # 障碍  % 新障碍   + 第一次搜索的路径 S 起点 E 终点
        if state not in [".", "@", "#", "%", "+", "S", "E"]:
            return
        self.state = state


class Map(object):
    def __init__(self, row, col):
        self.row = row
        self.col = col
        self.map = self.init_map()

    def init_map(self):
        map_list = []
        for i in range(self.row):
            temp = []
            for j in range(self.col):
                temp.append(State(i, j))
            map_list.append(temp)
        return map_list

    def get_neighbors(self, state):
        state_list = []
        for i in [-1, 0, 1]:
            for j in [-1, 0, 1]:
                if i == 0 and j == 0:
                    continue
                if state.x + i < 0 or state.x + i >= self.row:
                    continue
                if state.y + j < 0 or state.y + j >= self.col:
                    continue
                state_list.append(self.map[state.x + i][state.y + j])
        return state_list

    def set_obstacle(self, point_list):
        for i, j in point_list:
            if i < 0 or i >= self.row or j < 0 or j >= self.col:
                continue
            self.map[i][j].set_state("#")


class DStar(object):
    def __init__(self, maps):
        self.map = maps
        self.open_list = set()

    def process_state(self):
        x = self.min_state()
        if x is None:
            return -1

        old_k = self.min_k_value()
        self.remove(x)

        print("In process_state:(", x.x, ", ", x.y, ", ", x.k, ")")

        # raise状态的点，包含两种情况：①有障碍信息，不知道怎么去终点的点  ②找到了到终点的路径，但是这条路径比最初没障碍的路径长，还要考察一下
        if old_k < x.h:
            for y in self.map.get_neighbors(x):
                if old_k >= y.h and x.h > y.h + x.cost(y):
                    x.parent = y
                    x.h = y.h + x.cost(y)

        # low状态的点
        if old_k == x.h:  # 注意这个开头的if，不可以是elif，不然算法就不对了。某网上资源是有错误的
            for y in self.map.get_neighbors(x):
                if ((y.t == "new") or
                        (y.parent == x and y.h != x.h + x.cost(y)) or
                        (y.parent != x and y.h > x.h + x.cost(y))):
                    y.parent = x
                    self.insert_node(y, x.h + x.cost(y))
        else:  # raise状态的点
            for y in self.map.get_neighbors(x):
                if (y.t == "new") or (y.parent == x and y.h != x.h + x.cost(y)):
                    y.parent = x
                    self.insert_node(y, x.h + x.cost(y))
                else:
                    if y.parent != x and y.h > x.h + x.cost(y):
                        x.k = x.h
                        self.insert_node(x, x.h)
                    else:
                        if y.parent != x and x.h > y.h + x.cost(y) and y.t == "close" and y.h > old_k:
                            self.insert_node(y, y.h)
        return self.min_k_value()

    def min_state(self):
        if not self.open_list:
            print("Open_list is NULL")
            return None
        result = min(self.open_list, key=lambda x: x.k)  # 获取openlist中k值最小对应的节点
        if result.k >= maxsize / 2:
            return None
        return result

    def min_k_value(self):
        if not self.open_list:
            return -1
        result = min([x.k for x in self.open_list])  # 获取openlist表中值最小的k
        if result >= maxsize / 2:
            return -1
        return result

    def insert_node(self, state, h_new):
        if state.t == "new":
            state.k = h_new
        elif state.t == "open":
            state.k = min(state.k, h_new)
        elif state.t == "close":
            state.k = min(state.k, h_new)
        state.h = h_new
        state.t = "open"
        self.open_list.add(state)

    def remove(self, state):
        if state.t == "open":
            state.t = "close"

        self.open_list.remove(state)

    def modify_cost(self, state):
        if state.t == "close":
            self.insert_node(state, state.h)

    def run(self, start, end, obs_pic_path):
        self.insert_node(end, 0)
        while True:
            temp_min_k = self.process_state()
            if start.t == "close" or temp_min_k == -1:
                break
        start.set_state("S")
        s = start
        while s != end:
            s = s.parent
            if s is None:
                print("No route!")
                return
            s.set_state("+")
        s.set_state("E")

        # 添加噪声障碍点！！
        # rand_obs = set()
        # while len(rand_obs) < 1000:
        #     rand_obs.add((int(random.random()*self.map.row), int(random.random()*self.map.row)))

        # 根据图片添加障碍点
        rand_obs = set()
        # new_obs_pic = cv2.imread("./my_map_newobs.png")
        new_obs_pic = cv2.imread(obs_pic_path)
        for i in range(new_obs_pic.shape[0]):
            for j in range(new_obs_pic.shape[0]):
                if new_obs_pic[i][j][0] == 0 and new_obs_pic[i][j][1] == 0 and new_obs_pic[i][j][2] == 0:
                    rand_obs.add((i, j))

        temp_step = 0  # 当前机器人走了多少步(一步走一格)
        temp_s = start
        is_noresult = False  # 新障碍物是不是导致了无解
        while temp_s != end:
            if temp_step == NEW_OBS_STEP:
                # 观察到新障碍
                for i, j in rand_obs:
                    if self.map.map[i][j].state == "#":
                        continue
                    else:
                        self.map.map[i][j].set_state("%")  # 新增障碍物
                        self.modify_cost(self.map.map[i][j])

            k_min = self.min_k_value()
            while not k_min == -1:
                k_min = self.process_state()
                if k_min >= temp_s.h or k_min == -1:
                    # 条件之所以是>=x_c.h，是因为如果从x_c找到了到达目的地的路，那么自身的h就会下降，当搜索到k_min比这个h小时，
                    # 证明需要超过“从当前点到终点的最短路径”的代价的路径已经找完了，再搜也只会找到更长的路径，所以没必要找了，其他
                    # 解都不如这个优。如果一直找不到解，那么x_c.h会是一直是无穷，那么就是说整个openlist都会被搜索完，导致其变为
                    # 空。所以就是无解
                    is_noresult = (k_min == -1)
                    break

            if is_noresult:
                break

            if temp_step == NEW_OBS_STEP:
                draw_s = temp_s
                while not draw_s == end:
                    draw_s.set_state("@")
                    draw_s = draw_s.parent

            temp_s = temp_s.parent
            temp_step += 1

        temp_s.set_state("E")


if __name__ == "__main__":
    NEW_OBS_STEP = 38  # 在走了多少步之后发现新障碍
    map_png = "my_map.png"  # 初始地图png图片
    obs_png = "my_map_newobs.png"  # 新增障碍物png图片，要跟初始地图相同大小，黑色认为是新障碍物

    my_map = cv2.imread(map_png)
    _x_range_max = my_map.shape[0]
    _y_range_max = my_map.shape[1]
    mh = Map(_x_range_max, _y_range_max)
    for i in range(_x_range_max):
        for j in range(_y_range_max):
            if my_map[i][j][0] == 0 and my_map[i][j][1] == 0 and my_map[i][j][2] == 0:
                # png图片里黑色的点认为是障碍物
                mh.set_obstacle([[i, j]])

    start = mh.map[0][0]  # 起点为（0,0）,左上角
    end = mh.map[_x_range_max - 1][_y_range_max - 1]  # 终点为（max_x-1,max_y-1），右下角

    dstar = DStar(mh)
    dstar.run(start, end, obs_png)
    for i in range(_x_range_max):
        for j in range(_y_range_max):
            if dstar.map.map[i][j].state[0] == "@":  # 红色格子为发现新障碍物重规划后的路径
                my_map[i][j][0] = 0
                my_map[i][j][1] = 0
                my_map[i][j][2] = 255
            elif dstar.map.map[i][j].state[0] == "+":  # 蓝色格子为第一次搜索的路径
                my_map[i][j][0] = 255
                my_map[i][j][1] = 0
                my_map[i][j][2] = 0
            elif dstar.map.map[i][j].state[0] == "%":  # 紫色为新发现的障碍物
                my_map[i][j][0] = 255
                my_map[i][j][1] = 0
                my_map[i][j][2] = 255
            elif dstar.map.map[i][j].state[0] == "E":  # 终点
                my_map[i][j][0] = 128
                my_map[i][j][1] = 0
                my_map[i][j][2] = 128

    cv2.imshow("xx", my_map)
    cv2.waitKey()
    cv2.imwrite("my_map_result.png", my_map)