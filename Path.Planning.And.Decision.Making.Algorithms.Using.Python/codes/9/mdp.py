import numpy as np
import matplotlib.pyplot as plt

# 定义网格大小
grid_size = (5, 5)
grid = np.zeros(grid_size)

# 定义起点和终点
start = (0, 0)
goal = (4, 4)

# 定义障碍物
obstacles = [(1, 2), (2, 2), (3, 2)]

# 设置奖励函数
reward = np.full(grid_size, -1)
reward[goal] = 100  # 到达目标位置时的正奖励
for obs in obstacles:
    reward[obs] = -100  # 碰到障碍物时的负奖励

# 定义动作集
actions = ['up', 'down', 'left', 'right']
action_vectors = {
    'up': (-1, 0),
    'down': (1, 0),
    'left': (0, -1),
    'right': (0, 1)
}


# 定义值迭代算法
def value_iteration(grid, reward, gamma=0.9, theta=0.0001):
    value = np.zeros_like(reward)
    policy = np.full(reward.shape, '', dtype=object)
    delta = theta + 1
    while delta > theta:
        delta = 0
        for i in range(grid.shape[0]):
            for j in range(grid.shape[1]):
                if (i, j) == goal or (i, j) in obstacles:
                    continue
                v = value[i, j]
                action_values = []
                for action in actions:
                    di, dj = action_vectors[action]
                    ni, nj = i + di, j + dj
                    if 0 <= ni < grid.shape[0] and 0 <= nj < grid.shape[1]:
                        action_values.append(reward[ni, nj] + gamma * value[ni, nj])
                    else:
                        action_values.append(-np.inf)
                value[i, j] = max(action_values)
                policy[i, j] = actions[np.argmax(action_values)]
                delta = max(delta, abs(v - value[i, j]))
    return value, policy


# 执行值迭代算法
value, policy = value_iteration(grid, reward)

# 输出最优价值函数和策略
print("Optimal Value Function:")
print(value)
print("\nOptimal Policy:")
print(policy)


# 显示最优路径
def display_policy(policy, start, goal):
    path = []
    current = start
    while current != goal:
        path.append(current)
        action = policy[current]
        di, dj = action_vectors[action]
        current = (current[0] + di, current[1] + dj)
    path.append(goal)
    return path


path = display_policy(policy, start, goal)
print("\nOptimal Path:")
print(path)


# 可视化函数
def plot_grid(grid, start, goal, obstacles, path):
    fig, ax = plt.subplots()
    ax.set_xlim(-0.5, grid.shape[1] - 0.5)
    ax.set_ylim(-0.5, grid.shape[0] - 0.5)
    ax.set_xticks(np.arange(-0.5, grid.shape[1], 1))
    ax.set_yticks(np.arange(-0.5, grid.shape[0], 1))
    ax.grid(which="both")

    # 绘制起点、终点和障碍物
    ax.plot(start[1], start[0], "go", markersize=10)  # 起点标记为绿色圆圈
    ax.plot(goal[1], goal[0], "ro", markersize=10)  # 终点标记为红色圆圈
    for obs in obstacles:
        ax.plot(obs[1], obs[0], "ks", markersize=10)  # 障碍物标记为黑色方块

    # 绘制路径
    path_x, path_y = zip(*path)
    ax.plot(path_y, path_x, "b-", marker="o", markersize=5)  # 路径标记为蓝色线条和圆圈

    plt.gca().invert_yaxis()
    plt.show()


# 绘制网格地图和路径线路
plot_grid(grid, start, goal, obstacles, path)
