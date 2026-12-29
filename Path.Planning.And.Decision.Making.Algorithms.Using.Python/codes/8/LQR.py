import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import solve_continuous_are

class LQRPathPlanner:
    def __init__(self, initial_state, final_state, obstacles, dt=0.1, max_time=10):
        self.initial_state = initial_state
        self.final_state = final_state
        self.obstacles = obstacles
        self.dt = dt
        self.max_time = max_time

        self.A = np.array([[1, dt],
                           [0, 1]])
        self.B = np.array([[0],
                           [dt]])

        self.Q = np.eye(2)  # 状态权重矩阵
        self.R = np.eye(1)  # 控制权重矩阵

    def solve_lqr(self):
        P = solve_continuous_are(-self.A, self.B, self.Q, self.R)
        K = np.linalg.inv(self.R).dot(self.B.T.dot(P))
        return K

    def is_collision_free(self, state):
        for obstacle in self.obstacles:
            if np.linalg.norm(state - obstacle) < 1:
                return False
        return True

    def simulate(self, K):
        state = self.initial_state
        states = [state]
        times = [0]

        for t in np.arange(0, self.max_time, self.dt):
            control = -K.dot(state - self.final_state)
            state = self.A.dot(state) + self.B.dot(control)

            if not self.is_collision_free(state):
                # 如果发生碰撞，则停止机器人移动
                state = states[-1]
            else:
                states.append(state)
                times.append(t + self.dt)

            if np.linalg.norm(state - self.final_state) < 0.1:
                break

        return np.array(states), np.array(times)

    def plot(self, states, times):
        plt.plot(states[:, 0], states[:, 1], label='Path')
        plt.scatter(self.initial_state[0], self.initial_state[1], color='blue', label='Start')
        plt.scatter(self.final_state[0], self.final_state[1], color='red', label='Goal')
        for obstacle in self.obstacles:
            circle = plt.Circle(obstacle, 1, color='gray', fill=True)
            plt.gca().add_patch(circle)
        plt.xlabel('X')
        plt.ylabel('Y')
        plt.title('LQR Path Planner with Obstacles')
        plt.legend()
        plt.grid(True)
        plt.show()

# Example usage
initial_state = np.array([0, 0])
final_state = np.array([10, 10])
obstacles = np.array([[3, 3], [5, 5], [7, 7]])

planner = LQRPathPlanner(initial_state, final_state, obstacles)
K = planner.solve_lqr()
states, times = planner.simulate(K)
planner.plot(states, times)
