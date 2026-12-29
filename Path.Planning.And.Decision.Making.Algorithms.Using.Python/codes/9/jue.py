import random

import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

# 假设的数据集，特征包括：周围车辆的速度，相对距离，道路宽度等
# 标签为：0-保持当前车道，1-安全超车
data = {
    'other_car_speed': [10, 15, 20, 5, 10, 8, 12, 18],
    'relative_distance': [50, 30, 100, 80, 70, 60, 40, 20],
    'road_width': [3, 4, 4, 2, 3, 3, 4, 3],
    'label': [0, 0, 0, 1, 0, 1, 1, 0]
}

# 转换为pandas DataFrame（这里用字典模拟）
columns = ['other_car_speed', 'relative_distance', 'road_width', 'label']
df = pd.DataFrame(data, columns=columns)

# 特征和标签
X = df.iloc[:, :-1]  # 特征
y = df['label']     # 标签

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=1)

# 使用决策树分类器
clf = DecisionTreeClassifier()
clf.fit(X_train, y_train)

# 模拟实时决策
def autonomous_driving(current_speed, traffic_light, traffic_speed_limit):
    if traffic_light == 'green':
        return min(current_speed, traffic_speed_limit)
    elif traffic_light == 'red':
        return 0
    else:
        return current_speed  # 假设黄灯时不改变速度

# 模拟决策树预测是否超车
def should_overtake(other_car_speed, relative_distance, road_width):
    prediction = clf.predict([[other_car_speed, relative_distance, road_width]])
    return bool(prediction[0])

# 模拟自动驾驶汽车的状态
current_speed = 20  # 初始速度
traffic_light = 'green'  # 初始交通信号
traffic_speed_limit = 30  # 速度限制

# 模拟周围车辆的状态
other_car_speed = 15  # 周围车辆的速度
relative_distance = 50  # 与周围车辆的相对距离
road_width = 4  # 道路宽度

# 规则引擎调整车速
adjusted_speed = autonomous_driving(current_speed, traffic_light, traffic_speed_limit)

# 决策树算法决定是否超车
overtake_decision = should_overtake(other_car_speed, relative_distance, road_width)

print(f"Current speed: {current_speed}, Adjusted speed: {adjusted_speed}")
print("Overtake decision:", "Safe to overtake" if overtake_decision else "Stay in lane")

# 根据决策调整速度
if overtake_decision:
    current_speed += 5  # 假设超车时增加5的速度

print(f"New speed after decision: {current_speed}")