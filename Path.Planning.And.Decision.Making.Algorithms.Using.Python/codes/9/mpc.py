import numpy as np
import matplotlib.pyplot as plt

# 机器人动力学模型
A = 1.0
B = 0.1

# MPC参数
N = 10
Q = np.eye(N)
R = 0.1 * np.eye(N)

# 目标速度
target_velocity = 5.0

# 目标轨迹生成
desired_trajectory = target_velocity * np.ones(N)

# 模拟机器人速度演变
current_velocity = 0.0
velocity_history = [current_velocity]

for _ in range(50):
    # 优化控制输入
    u_optimal = np.random.rand(N)  # 这里简单地使用随机生成的控制输入，实际应用需要使用MPC求解器

    # 模拟机器人速度演变
    for i in range(N):
        current_velocity += A * u_optimal[i] - B * current_velocity
        velocity_history.append(current_velocity)

# 绘制结果
plt.plot(velocity_history, label='Robot Velocity')
plt.plot(desired_trajectory, label='Desired Velocity', linestyle='--')
plt.xlabel('Time Steps')
plt.ylabel('Velocity')
plt.legend()
plt.title('MPC-based Velocity Control for Robot')
plt.show()
