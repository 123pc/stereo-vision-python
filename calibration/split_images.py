import cv2
import os
from glob import glob

# 配置路径
input_dir = "data/photo/before_spilt"  # 存放拼接图的目录
output_left_dir = "data/photo/after_spilt/left"  # 左图输出目录
output_right_dir = "data/photo/after_spilt/right"  # 右图输出目录

# 创建输出目录
os.makedirs(output_left_dir, exist_ok=True)
os.makedirs(output_right_dir, exist_ok=True)

# 获取所有拼接图（假设格式为jpg）
stitched_images = glob(os.path.join(input_dir, "*.jpg"))

for i, img_path in enumerate(stitched_images):
    # 读取拼接图
    img = cv2.imread(img_path)
    if img is None:
        print(f"跳过无效图片: {img_path}")
        continue
    
    # 获取图像尺寸（高度h，宽度w）
    h, w = img.shape[:2]
    
    # 分割左右图像（假设左右宽度相等）
    half_w = w // 2
    left_img = img[:, :half_w]  # 左半部分
    right_img = img[:, half_w:]  # 右半部分
    
    # 保存分割后的图像
    left_save_path = os.path.join(output_left_dir, f"leftPic{i}.jpg")
    right_save_path = os.path.join(output_right_dir, f"rightPic{i}.jpg")
    cv2.imwrite(left_save_path, left_img)
    cv2.imwrite(right_save_path, right_img)
    print(f"已分割第{i}对: {left_save_path} 和 {right_save_path}")