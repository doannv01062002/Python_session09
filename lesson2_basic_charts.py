"""
Lesson 2: Biểu đồ cơ bản — line, scatter, bar, hist
"""

import matplotlib.pyplot as plt
import numpy as np

# Tạo dữ liệu mẫu
x = np.linspace(0, 10, 50)
y1 = np.sin(x)
y2 = np.cos(x)

# Ví dụ 1: Line plot (Biểu đồ đường)
print("Ví dụ 1: Line Plot")
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, y1, 'b-', label='sin(x)', linewidth=2)
ax.plot(x, y2, 'r--', label='cos(x)', linewidth=2)
ax.set_title('Line Plot - Biểu đồ đường', fontsize=14, fontweight='bold')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.legend()
ax.grid(True, alpha=0.3)
plt.savefig('lesson2_line_plot.png')
plt.show()

# Ví dụ 2: Scatter plot (Biểu đồ phân tán)
print("\nVí dụ 2: Scatter Plot")
np.random.seed(42)
n = 50
x_scatter = np.random.rand(n) * 10
y_scatter = np.random.rand(n) * 10
colors = np.random.rand(n)
sizes = np.random.rand(n) * 500

fig, ax = plt.subplots(figsize=(10, 6))
scatter = ax.scatter(x_scatter, y_scatter, c=colors, s=sizes, alpha=0.6, cmap='viridis')
ax.set_title('Scatter Plot - Biểu đồ phân tán', fontsize=14, fontweight='bold')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
plt.colorbar(scatter, label='Màu sắc')
ax.grid(True, alpha=0.3)
plt.savefig('lesson2_scatter_plot.png')
plt.show()

# Ví dụ 3: Bar chart (Biểu đồ cột)
print("\nVí dụ 3: Bar Chart")
categories = ['Python', 'Java', 'JavaScript', 'C++', 'C#']
values = [85, 70, 65, 60, 55]
colors_bar = ['#3776ab', '#f89820', '#f7df1e', '#00599c', '#68217a']

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Bar chart dọc
ax1.bar(categories, values, color=colors_bar, edgecolor='black', linewidth=1.5)
ax1.set_title('Bar Chart (Vertical) - Biểu đồ cột dọc', fontsize=12, fontweight='bold')
ax1.set_ylabel('Popularity Score')
ax1.grid(axis='y', alpha=0.3)

# Bar chart ngang
ax2.barh(categories, values, color=colors_bar, edgecolor='black', linewidth=1.5)
ax2.set_title('Bar Chart (Horizontal) - Biểu đồ cột ngang', fontsize=12, fontweight='bold')
ax2.set_xlabel('Popularity Score')
ax2.grid(axis='x', alpha=0.3)

plt.tight_layout()
plt.savefig('lesson2_bar_chart.png')
plt.show()

# Ví dụ 4: Histogram (Biểu đồ tần suất)
print("\nVí dụ 4: Histogram")
np.random.seed(42)
data1 = np.random.normal(100, 15, 1000)
data2 = np.random.normal(120, 20, 1000)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

# Histogram đơn giản
ax1.hist(data1, bins=30, color='skyblue', edgecolor='black', alpha=0.7)
ax1.set_title('Histogram - Biểu đồ tần suất', fontsize=12, fontweight='bold')
ax1.set_xlabel('Giá trị')
ax1.set_ylabel('Tần suất')
ax1.grid(axis='y', alpha=0.3)

# Histogram với nhiều dữ liệu
ax2.hist([data1, data2], bins=30, label=['Dataset 1', 'Dataset 2'], 
         color=['skyblue', 'salmon'], edgecolor='black', alpha=0.7)
ax2.set_title('Histogram - So sánh nhiều dữ liệu', fontsize=12, fontweight='bold')
ax2.set_xlabel('Giá trị')
ax2.set_ylabel('Tần suất')
ax2.legend()
ax2.grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('lesson2_histogram.png')
plt.show()

# Ví dụ 5: Kết hợp các loại biểu đồ
print("\nVí dụ 5: Kết hợp 4 loại biểu đồ")
fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Line
axes[0, 0].plot(x, y1, 'b-', linewidth=2)
axes[0, 0].set_title('Line Plot')
axes[0, 0].grid(True, alpha=0.3)

# Scatter
axes[0, 1].scatter(x_scatter, y_scatter, c=colors, s=100, alpha=0.6, cmap='plasma')
axes[0, 1].set_title('Scatter Plot')
axes[0, 1].grid(True, alpha=0.3)

# Bar
axes[1, 0].bar(categories, values, color=colors_bar)
axes[1, 0].set_title('Bar Chart')
axes[1, 0].tick_params(axis='x', rotation=45)

# Histogram
axes[1, 1].hist(data1, bins=30, color='green', alpha=0.7, edgecolor='black')
axes[1, 1].set_title('Histogram')
axes[1, 1].grid(axis='y', alpha=0.3)

plt.tight_layout()
plt.savefig('lesson2_combined.png')
plt.show()

print("\n✓ Đã hoàn thành các ví dụ Lesson 2!")
