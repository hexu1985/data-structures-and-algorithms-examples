import cv2
import numpy as np

# 创建空白地图
map_size = (200, 200)  # 地图尺寸
map_img = np.zeros((map_size[0], map_size[1], 3), dtype=np.uint8)  # 创建空白地图
map_img[:, :] = (255, 255, 255)  # 设置地图为白色

# 绘制起点和终点
start_point = (20, 20)
end_point = (180, 180)
cv2.circle(map_img, start_point, 5, (0, 0, 255), -1)  # 绘制红色起点
cv2.circle(map_img, end_point, 5, (0, 255, 0), -1)  # 绘制绿色终点

# 绘制多个不规则形状的障碍物
# 矩形障碍物
rect1 = [(40, 40), (80, 80)]
rect2 = [(120, 40), (160, 80)]
cv2.rectangle(map_img, rect1[0], rect1[1], (0, 0, 0), -1)  # 绘制黑色矩形障碍物
cv2.rectangle(map_img, rect2[0], rect2[1], (0, 0, 0), -1)  # 绘制黑色矩形障碍物

# 五角星形障碍物
star = np.array([[(140, 160), (150, 140), (160, 160), (140, 145), (160, 145)]], np.int32)
cv2.fillPoly(map_img, [star], color=(0, 0, 0))  # 填充黑色五角星形障碍物

# 保存地图图片
cv2.imwrite("my_map.png", map_img)

# 创建包含黑色矩形障碍物的图像
obs_img = np.zeros((map_size[0], map_size[1], 3), dtype=np.uint8)  # 创建空白地图
obs_img[:, :] = (255, 255, 255)  # 设置地图为白色

# 绘制黑色矩形障碍物
obs_rect = [(80, 80), (120, 120)]
cv2.rectangle(obs_img, obs_rect[0], obs_rect[1], (0, 0, 0), -1)  # 绘制黑色矩形障碍物

# 保存障碍物图片
cv2.imwrite("my_map_newobs.png", obs_img)


