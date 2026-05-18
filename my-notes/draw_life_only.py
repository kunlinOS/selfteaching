import matplotlib.pyplot as plt
import numpy as np

# ===== 1. 环境配置：支持中文显示 =====
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows 用户用黑体，Mac 用户可改为 ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False    # 正常显示负号

# ===== 2. 读取数据 =====
# 确保该 txt 文件与本脚本在同一个文件夹下
data = np.genfromtxt('life-expectancy-china-1960-2016.txt',
                     delimiter=',',
                     names=['x', 'y'])

# ===== 3. 动态数据计算（代码的灵魂部分） =====
da1960  = data[0][1]   # 自动抓取第一行（1960年）的寿命数据
da2016  = data[-1][1]  # 自动抓取最后一行（2016年）的寿命数据
increase = (da2016 - da1960) / da1960  # 计算增长率

# 动态拼接出图表副标题，并自动格式化数字（:.2f 保留两位小数，:.2% 转为百分比）
note = 'from {:.2f} in 1960 to {:.2f} in 2016, increased  {:.2%}'\
    .format(da1960, da2016, increase)

# ===== 4. 绘图与美化 =====
plt.figure(figsize=(10, 5))  # 设置画布大小

# 绘制折线图，设置线条宽度为 2，让它看起来更有质感
plt.plot(data['x'], data['y'], color='tab:blue', linewidth=2)

# 设置坐标轴标签
plt.ylabel('Life Expectancy from Birth (预期寿命/岁)', fontsize=12)
plt.xlabel('Year (年份)', fontsize=12)

# X轴年份标签旋转45度，防止排版拥挤
plt.tick_params(axis='x', rotation=45)

# 将国家名称与刚刚计算出来的动态 note 拼接，\n 代表换行
plt.title('CHINA\n' + note, fontsize=13, fontweight='bold', pad=15)

# 自动调整布局，防止标题或坐标轴标签被窗口切掉
fig = plt.gcf()
fig.tight_layout()

# ===== 5. 渲染并展示图表 =====
# 如果想直接保存图片，可以把下面这行的注释取消掉：
# plt.savefig('life-expectancy-china-1960-2016.png', dpi=300)

plt.show()