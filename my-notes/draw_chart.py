import matplotlib.pyplot as plt
import numpy as np

# ===== 关键修复：加入这两行配置 =====
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows 用户用 SimHei（黑体），Mac 用户可以换成 ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False    # 正常显示负号
# ===================================

# 1. 载入数据（确保这两个文件和本脚本在同一文件夹）
lebdata = np.genfromtxt('life-expectancy-china-1960-2016.txt', delimiter=',', names=['x', 'y'])
hdidata = np.genfromtxt('hdi-china-1870-2015.txt', delimiter=',', names=['x', 'y'])

# 2. 创建画布和第一个坐标轴（左侧 Y 轴，用于 HDI）
fig, ax1 = plt.subplots(figsize=(10, 5))

color = 'tab:blue'
ax1.set_xlabel('Year (年份)', fontsize=12)
ax1.set_ylabel('Human Development Index (人类发展指数)', color=color, fontsize=12)
ax1.plot(hdidata['x'], hdidata['y'], color=color, linewidth=2, label='HDI')
ax1.tick_params(axis='y', labelcolor=color)
ax1.tick_params(axis='x', rotation=45) # 年份标签旋转45度防重叠

# 3. 创建共享 X 轴的第二个坐标轴（右侧 Y 轴，用于预期寿命）
ax2 = ax1.twinx()  

color = 'tab:red'
ax2.set_ylabel('Life Expectancy from Birth (预期寿命/岁)', color=color, fontsize=12)
ax2.plot(lebdata['x'], lebdata['y'], color=color, linewidth=2, linestyle='--', label='Life Expectancy')
ax2.tick_params(axis='y', labelcolor=color)

# 4. 加上图表标题和美化
plt.title('China: HDI vs Life Expectancy Historical Data', fontsize=14, fontweight='bold')
fig.tight_layout()  # 自动调整布局防止标签被裁剪

# 5. 显示图表
plt.show()