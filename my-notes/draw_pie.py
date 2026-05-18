import matplotlib.pyplot as plt

# ===== 1. 环境配置：支持中文显示（以备不时之需） =====
plt.rcParams['font.sans-serif'] = ['SimHei']  # Windows
plt.rcParams['axes.unicode_minus'] = False    # 正常显示负号

# ===== 2. 准备数据 =====
# 273人专业对口，727人专业不对口
labels = ['Major Match (专业对口)', '']
sizes = [273, 727]
colors = ['#E2E2E2', '#6392BF']  # 灰色代表对口，冷蓝色代表那块巨大的不对口阴影
explode = (0, 0.08)              # 让第二块（不对口）微微翘起，制造视觉冲击

# ===== 3. 建立画布与绘制饼图 =====
plt.figure(figsize=(7, 7))  # 饼图通常用 1:1 的正方形画布

plt.pie(sizes,
        labels=labels,
        explode=explode,
        autopct='%1.1f%%',   # 自动计算并显示百分比（保留一位小数）
        colors=colors,
        startangle=270,      # 从正下方开始旋转
        shadow=True,         # 开启逼真的阴影效果
        textprops={'fontsize': 12, 'weight': 'bold'}) # 放大并加粗字体

# ===== 4. 加上点睛之笔的标题 =====
plt.title('大学毕业生“专业对口”的残酷真相\n(数据来源：纽约联邦储备银行)', 
          fontsize=14, 
          fontweight='bold', 
          pad=20)

# ===== 5. 自动优化布局并产出 =====
fig = plt.gcf()
fig.tight_layout()

# 自动保存高清晰度图片
plt.savefig('major-match-job.png', dpi=300, transparent=True)
print("🎯 饼图已成功绘制并保存为 'major-match-job.png'！")

plt.show()