import math
import sys
import numpy as np
import matplotlib.pyplot as plt

# 定义机器人状态
class RobotState:
    def __init__(self, x, y, theta, v, omega):
        self.x = x
        self.y = y
        self.theta = theta
        self.v = v
        self.omega = omega

# 定义障碍物
class Obstacle:
    def __init__(self, x, y):
        self.x = x
        self.y = y

# DWA算法类
class DynamicWindowApproach:
    def __init__(self, max_v, min_v, max_omega, min_omega, v_resolution, omega_resolution, predict_time, goal_distance_weight, obstacle_distance_weight):
        self.max_v = max_v
        self.min_v = min_v
        self.max_omega = max_omega
        self.min_omega = min_omega
        self.v_resolution = v_resolution
        self.omega_resolution = omega_resolution
        self.predict_time = predict_time
        self.goal_distance_weight = goal_distance_weight
        self.obstacle_distance_weight = obstacle_distance_weight

    # 计算机器人轨迹评分
    def calculate_trajectory_score(self, robot, goal, obstacles):
        goal_distance = math.sqrt((robot.x - goal.x) ** 2 + (robot.y - goal.y) ** 2)

        min_obstacle_distance = sys.maxsize
        for obstacle in obstacles:
            obstacle_distance = math.sqrt((robot.x - obstacle.x) ** 2 + (robot.y - obstacle.y) ** 2)
            min_obstacle_distance = min(min_obstacle_distance, obstacle_distance)

        trajectory_score = self.goal_distance_weight * goal_distance + self.obstacle_distance_weight * (1.0 / min_obstacle_distance)
        return trajectory_score

    # 使用DWA算法选择最优轨迹
    def select_best_trajectory(self, robot, goal, obstacles):
        best_score = -sys.maxsize
        best_trajectory = None
        trajectory_points = []

        for v in self.generate_range(self.min_v, self.max_v, self.v_resolution):
            for omega in self.generate_range(self.min_omega, self.max_omega, self.omega_resolution):
                predicted_state = self.predict_next_state(robot, v, omega)

                score = self.calculate_trajectory_score(predicted_state, goal, obstacles)

                if score > best_score:
                    best_score = score
                    best_trajectory = predicted_state

                trajectory_points.append((predicted_state.x, predicted_state.y))

        print(f"Best trajectory: x={best_trajectory.x}, y={best_trajectory.y}, theta={best_trajectory.theta}, v={best_trajectory.v}, omega={best_trajectory.omega}, Score={best_score}")

        # 可视化
        self.plot(robot, goal, obstacles, trajectory_points)

        # 更新机器人状态
        robot.x = best_trajectory.x
        robot.y = best_trajectory.y
        robot.theta = best_trajectory.theta

        # 判断是否到达终点
        if math.sqrt((robot.x - goal.x) ** 2 + (robot.y - goal.y) ** 2) < 0.1:
            print("Robot reached the goal!")
            return True
        else:
            return False

    # 预测下一个状态
    def predict_next_state(self, current_state, v, omega):
        next_state = RobotState(0, 0, 0, 0, 0)
        next_state.x = current_state.x + v * math.cos(current_state.theta) * self.predict_time
        next_state.y = current_state.y + v * math.sin(current_state.theta) * self.predict_time
        next_state.theta = current_state.theta + omega * self.predict_time
        next_state.v = v
        next_state.omega = omega
        return next_state

    # 生成指定范围的值
    def generate_range(self, start, end, step):
        while start <= end:
            yield start
            start += step

    # 可视化
    def plot(self, robot, goal, obstacles, trajectory_points):
        plt.figure()
        plt.scatter(robot.x, robot.y, color='green', label='Robot')
        plt.scatter(goal.x, goal.y, color='red', label='Goal')
        for obstacle in obstacles:
            plt.scatter(obstacle.x, obstacle.y, color='gray', label='Obstacle')
        plt.plot([point[0] for point in trajectory_points], [point[1] for point in trajectory_points], color='blue', label='Best Trajectory')
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.title('Dynamic Window Approach')
        plt.legend()
        plt.grid(True)
        plt.show()

def main():
    # 初始化机器人状态和目标点
    robot = RobotState(0.0, 0.0, 0.0, 0.0, 0.0)
    goal = RobotState(10.0, 10.0, 0.0, 0.0, 0.0)

    # 初始化障碍物
    obstacles = [Obstacle(3.0, 3.0), Obstacle(5.0, 6.0), Obstacle(8.0, 8.0)]

    # 创建DWA算法对象
    dwa = DynamicWindowApproach(1.0, 0.0, 1.0, -1.0, 0.1, 0.1, 1.0, 1.0, 1.0)

    # 使用DWA算法选择最优轨迹并可视化
    reached_goal = False
    while not reached_goal:
        reached_goal = dwa.select_best_trajectory(robot, goal, obstacles)

if __name__ == "__main__":
    main()
