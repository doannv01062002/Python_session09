"""
Lesson 4: Subplots — bố cục nhiều biểu đồ
"""

import matplotlib.pyplot as plt
import numpy as np

# Ví dụ 1: Subplots cơ bản (lưới đều)
print("Ví dụ 1: Subplots cơ bản - Lưới 2x2")
x = np.linspace(0, 10, 100)

fig, axes = plt.subplots(2, 2, figsize=(12, 10))

# Subplot 1: Sin
axes[0, 0].plot(x, np.sin(x), 'b-', linewidth=2)
axes[0, 0].set_title('sin(x)', fontsize=12, fontweight='bold')
axes[0, 0].grid(True, alpha=0.3)

# Subplot 2: Cos
axes[0, 1].plot(x, np.cos(x), 'r-', linewidth=2)
axes[0, 1].set_title('cos(x)', fontsize=12, fontweight='bold')
axes[0, 1].grid(True, alpha=0.3)

# Subplot 3: Tan
axes[1, 0].plot(x, np.tan(x), 'g-', linewidth=2)
axes[1, 0].set_title('tan(x)', fontsize=12, fontweight='bold')
axes[1, 0].set_ylim(-10, 10)
axes[1, 0].grid(True, alpha=0.3)

# Subplot 4: Exp
axes[1, 1].plot(x, np.exp(x/5), 'm-', linewidth=2)
axes[1, 1].set_title('exp(x/5)', fontsize=12, fontweight='bold')
axes[1, 1].grid(True, alpha=0.3)

plt.suptitle('Subplots 2x2 - Các hàm toán học', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('lesson4_subplots_basic.png')
plt.show()

# Ví dụ 2: Subplots với các kích thước khác nhau
print("\nVí dụ 2: Subplots với gridspec")
from matplotlib.gridspec import GridSpec

fig = plt.figure(figsize=(12, 8))
gs = GridSpec(3, 3, figure=fig)

# Subplot lớn chiếm 2 hàng, 2 cột
ax1 = fig.add_subplot(gs[0:2, 0:2])
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x), 'b-', linewidth=2)
ax1.plot(x, np.cos(x), 'r-', linewidth=2)
ax1.set_title('Biểu đồ chính (2x2)', fontsize=12, fontweight='bold')
ax1.legend(['sin(x)', 'cos(x)'])
ax1.grid(True, alpha=0.3)

# Subplot nhỏ bên phải
ax2 = fig.add_subplot(gs[0, 2])
ax2.hist(np.random.randn(1000), bins=20, color='green', alpha=0.7)
ax2.set_title('Histogram', fontsize=10)

# Subplot nhỏ bên phải dưới
ax3 = fig.add_subplot(gs[1, 2])
ax3.scatter(np.random.rand(50), np.random.rand(50), alpha=0.6)
ax3.set_title('Scatter', fontsize=10)

# Subplot dưới cùng (chiếm 1 hàng, 3 cột)
ax4 = fig.add_subplot(gs[2, :])
categories = ['A', 'B', 'C', 'D', 'E']
values = [23, 45, 56, 78, 32]
ax4.bar(categories, values, color=['red', 'blue', 'green', 'orange', 'purple'])
ax4.set_title('Bar Chart (1x3)', fontsize=12, fontweight='bold')
ax4.grid(axis='y', alpha=0.3)

plt.suptitle('Subplots với GridSpec - Kích thước linh hoạt', 
             fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('lesson4_gridspec.png')
plt.show()

# Ví dụ 3: Subplots chia sẻ trục
print("\nVí dụ 3: Subplots chia sẻ trục")
x = np.linspace(0, 10, 100)

# Chia sẻ trục X
fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(10, 10), sharex=True)

ax1.plot(x, np.sin(x), 'b-', linewidth=2)
ax1.set_title('sin(x)')
ax1.grid(True, alpha=0.3)
ax1.set_ylabel('Amplitude')

ax2.plot(x, np.sin(2*x), 'r-', linewidth=2)
ax2.set_title('sin(2x)')
ax2.grid(True, alpha=0.3)
ax2.set_ylabel('Amplitude')

ax3.plot(x, np.sin(3*x), 'g-', linewidth=2)
ax3.set_title('sin(3x)')
ax3.grid(True, alpha=0.3)
ax3.set_xlabel('X axis')
ax3.set_ylabel('Amplitude')

plt.suptitle('Subplots chia sẻ trục X', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('lesson4_shared_axis.png')
plt.show()

# Ví dụ 4: Subplots lồng nhau
print("\nVí dụ 4: Subplots lồng nhau (nested)")
fig = plt.figure(figsize=(12, 8))

# Subplot chính
ax_main = plt.subplot(1, 1, 1)
x = np.linspace(0, 10, 100)
y = np.sin(x) * np.exp(-x/10)
ax_main.plot(x, y, 'b-', linewidth=2)
ax_main.set_title('Biểu đồ chính với subplot lồng', fontsize=14, fontweight='bold')
ax_main.set_xlabel('X axis')
ax_main.set_ylabel('Y axis')
ax_main.grid(True, alpha=0.3)

# Tạo subplot nhỏ lồng vào (inset axes)
from mpl_toolkits.axes_grid1.inset_locator import inset_axes

# Inset 1: Phóng to vùng đầu
ax_inset1 = inset_axes(ax_main, width="30%", height="30%", loc='upper right')
x_zoom = x[0:20]
y_zoom = y[0:20]
ax_inset1.plot(x_zoom, y_zoom, 'r-', linewidth=2)
ax_inset1.set_title('Zoom: 0-2', fontsize=8)
ax_inset1.grid(True, alpha=0.3)

# Inset 2: Histogram
ax_inset2 = inset_axes(ax_main, width="30%", height="30%", loc='lower left')
ax_inset2.hist(y, bins=20, color='green', alpha=0.7)
ax_inset2.set_title('Distribution', fontsize=8)

plt.savefig('lesson4_nested.png')
plt.show()

# Ví dụ 5: Dashboard với nhiều loại biểu đồ
print("\nVí dụ 5: Dashboard - Bố cục phức tạp")
np.random.seed(42)

fig = plt.figure(figsize=(16, 10))
gs = GridSpec(3, 4, figure=fig, hspace=0.3, wspace=0.3)

# 1. Time series (chiếm 2 cột)
ax1 = fig.add_subplot(gs[0, :2])
dates = np.arange(30)
sales = 100 + np.cumsum(np.random.randn(30) * 5)
ax1.plot(dates, sales, 'b-o', linewidth=2, markersize=4)
ax1.fill_between(dates, sales, alpha=0.3)
ax1.set_title('Doanh thu 30 ngày', fontweight='bold')
ax1.grid(True, alpha=0.3)

# 2. Pie chart
ax2 = fig.add_subplot(gs[0, 2:])
categories = ['A', 'B', 'C', 'D']
sizes = [30, 25, 25, 20]
colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']
ax2.pie(sizes, labels=categories, colors=colors, autopct='%1.1f%%', startangle=90)
ax2.set_title('Phân bố danh mục', fontweight='bold')

# 3. Bar chart
ax3 = fig.add_subplot(gs[1, :2])
products = ['P1', 'P2', 'P3', 'P4', 'P5']
values = [45, 60, 55, 70, 50]
bars = ax3.bar(products, values, color='skyblue', edgecolor='navy', linewidth=2)
ax3.set_title('Top 5 sản phẩm', fontweight='bold')
ax3.grid(axis='y', alpha=0.3)

# 4. Scatter plot
ax4 = fig.add_subplot(gs[1, 2:])
x_scatter = np.random.rand(50) * 100
y_scatter = np.random.rand(50) * 100
ax4.scatter(x_scatter, y_scatter, c=x_scatter, cmap='viridis', s=100, alpha=0.6)
ax4.set_title('Tương quan dữ liệu', fontweight='bold')
ax4.grid(True, alpha=0.3)

# 5. Histogram (chiếm 2 cột)
ax5 = fig.add_subplot(gs[2, :2])
data = np.random.normal(100, 15, 1000)
ax5.hist(data, bins=30, color='coral', edgecolor='black', alpha=0.7)
ax5.set_title('Phân phối dữ liệu', fontweight='bold')
ax5.grid(axis='y', alpha=0.3)

# 6. Heatmap
ax6 = fig.add_subplot(gs[2, 2:])
heatmap_data = np.random.rand(5, 5)
im = ax6.imshow(heatmap_data, cmap='YlOrRd', aspect='auto')
ax6.set_title('Heatmap', fontweight='bold')
plt.colorbar(im, ax=ax6)

plt.suptitle('Dashboard Analytics - Bố cục nhiều biểu đồ', 
             fontsize=18, fontweight='bold', y=0.98)
plt.savefig('lesson4_dashboard.png', dpi=100, bbox_inches='tight')
plt.show()

print("\n✓ Đã hoàn thành các ví dụ Lesson 4!")
