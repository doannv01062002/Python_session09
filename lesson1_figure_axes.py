"""
Lesson 1: Figure/Axes - Các khái niệm cơ bản về Figure và Axes trong Matplotlib
"""

import matplotlib.pyplot as plt
import numpy as np

# Ví dụ 1: Tạo Figure và Axes đơn giản
print("Ví dụ 1: Tạo Figure và một Axes")
fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [1, 4, 2, 3])
ax.set_title('Figure với một Axes')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
plt.savefig('lesson1_example1.png')
plt.show()

# Ví dụ 2: Tạo Figure với nhiều Axes (subplots)
print("\nVí dụ 2: Figure với nhiều Axes (2x2)")
fig, axes = plt.subplots(2, 2, figsize=(10, 8))

# Vẽ trên từng Axes
axes[0, 0].plot([1, 2, 3], [1, 2, 3])
axes[0, 0].set_title('Axes 1')

axes[0, 1].plot([1, 2, 3], [3, 2, 1])
axes[0, 1].set_title('Axes 2')

axes[1, 0].plot([1, 2, 3], [2, 3, 1])
axes[1, 0].set_title('Axes 3')

axes[1, 1].plot([1, 2, 3], [1, 3, 2])
axes[1, 1].set_title('Axes 4')

plt.tight_layout()
plt.savefig('lesson1_example2.png')
plt.show()

# Ví dụ 3: Tùy chỉnh kích thước Figure
print("\nVí dụ 3: Tùy chỉnh kích thước Figure")
fig = plt.figure(figsize=(12, 4))

# Thêm Axes thủ công với vị trí tùy chỉnh
ax1 = fig.add_subplot(1, 3, 1)
ax1.plot([1, 2, 3], [1, 4, 9])
ax1.set_title('x²')

ax2 = fig.add_subplot(1, 3, 2)
ax2.plot([1, 2, 3], [1, 2, 3])
ax2.set_title('x')

ax3 = fig.add_subplot(1, 3, 3)
ax3.plot([1, 2, 3], [1, 8, 27])
ax3.set_title('x³')

plt.tight_layout()
plt.savefig('lesson1_example3.png')
plt.show()

# Ví dụ 4: Sử dụng add_axes để đặt Axes ở vị trí chính xác
print("\nVí dụ 4: Sử dụng add_axes")
fig = plt.figure(figsize=(8, 6))

# add_axes([left, bottom, width, height]) - tọa độ từ 0 đến 1
ax_main = fig.add_axes([0.1, 0.1, 0.8, 0.8])
ax_main.plot([1, 2, 3, 4], [1, 4, 2, 3], 'b-', linewidth=2)
ax_main.set_title('Main Axes')
ax_main.set_xlabel('X')
ax_main.set_ylabel('Y')

# Thêm Axes nhỏ (inset)
ax_inset = fig.add_axes([0.55, 0.55, 0.3, 0.3])
ax_inset.plot([1, 2, 3, 4], [1, 4, 2, 3], 'r-')
ax_inset.set_title('Inset')

plt.savefig('lesson1_example4.png')
plt.show()

print("\n✓ Đã hoàn thành các ví dụ Lesson 1!")
