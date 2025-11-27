"""
Lesson 3: Định dạng trục & chú giải — tick, legend, annotate
"""

import matplotlib.pyplot as plt
import numpy as np

# Ví dụ 1: Tùy chỉnh ticks (các điểm đánh dấu trên trục)
print("Ví dụ 1: Tùy chỉnh Ticks")
x = np.linspace(0, 2*np.pi, 100)
y = np.sin(x)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

# Ticks mặc định
ax1.plot(x, y, 'b-', linewidth=2)
ax1.set_title('Ticks mặc định')
ax1.grid(True, alpha=0.3)

# Ticks tùy chỉnh
ax2.plot(x, y, 'r-', linewidth=2)
ax2.set_title('Ticks tùy chỉnh')
# Đặt vị trí ticks
ax2.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
# Đặt nhãn cho ticks
ax2.set_xticklabels(['0', 'π/2', 'π', '3π/2', '2π'])
ax2.set_yticks([-1, -0.5, 0, 0.5, 1])
# Tùy chỉnh kích thước và màu sắc
ax2.tick_params(axis='x', labelsize=12, colors='red')
ax2.tick_params(axis='y', labelsize=12, colors='blue')
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('lesson3_ticks.png')
plt.show()

# Ví dụ 2: Legend (Chú giải)
print("\nVí dụ 2: Tùy chỉnh Legend")
x = np.linspace(0, 10, 100)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Legend cơ bản
axes[0, 0].plot(x, x, label='Linear', linewidth=2)
axes[0, 0].plot(x, x**2, label='Quadratic', linewidth=2)
axes[0, 0].plot(x, x**3, label='Cubic', linewidth=2)
axes[0, 0].legend()
axes[0, 0].set_title('Legend cơ bản')
axes[0, 0].grid(True, alpha=0.3)

# Legend ở các vị trí khác nhau
axes[0, 1].plot(x, np.sin(x), label='sin(x)', linewidth=2)
axes[0, 1].plot(x, np.cos(x), label='cos(x)', linewidth=2)
axes[0, 1].legend(loc='upper right', fontsize=12, framealpha=0.9)
axes[0, 1].set_title('Legend - upper right')
axes[0, 1].grid(True, alpha=0.3)

# Legend với nhiều cột
axes[1, 0].plot(x, x*0.5, label='0.5x', linewidth=2)
axes[1, 0].plot(x, x, label='x', linewidth=2)
axes[1, 0].plot(x, x*1.5, label='1.5x', linewidth=2)
axes[1, 0].plot(x, x*2, label='2x', linewidth=2)
axes[1, 0].legend(ncol=2, loc='upper left', fontsize=10)
axes[1, 0].set_title('Legend với 2 cột')
axes[1, 0].grid(True, alpha=0.3)

# Legend tùy chỉnh nâng cao
axes[1, 1].plot(x, np.exp(x/10), label='Exponential', linewidth=2, color='red')
axes[1, 1].plot(x, np.log(x+1), label='Logarithm', linewidth=2, color='blue')
axes[1, 1].legend(loc='best', fontsize=11, shadow=True, fancybox=True, 
                  framealpha=0.8, edgecolor='black', title='Functions')
axes[1, 1].set_title('Legend tùy chỉnh nâng cao')
axes[1, 1].grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('lesson3_legend.png')
plt.show()

# Ví dụ 3: Annotate (Chú thích)
print("\nVí dụ 3: Annotate - Chú thích điểm đặc biệt")
x = np.linspace(0, 10, 100)
y = np.sin(x) * np.exp(-x/10)

fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(x, y, 'b-', linewidth=2, label='f(x) = sin(x) * e^(-x/10)')

# Tìm điểm cực đại
max_idx = np.argmax(y)
max_x, max_y = x[max_idx], y[max_idx]

# Chú thích với mũi tên
ax.annotate('Cực đại',
            xy=(max_x, max_y),
            xytext=(max_x + 1, max_y + 0.2),
            arrowprops=dict(facecolor='red', shrink=0.05, width=2, headwidth=8),
            fontsize=12,
            bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7))

# Chú thích điểm giao với trục x
zero_crossings = [1.57, 4.71, 7.85]
for xc in zero_crossings:
    ax.annotate(f'x={xc:.2f}',
                xy=(xc, 0),
                xytext=(xc, -0.15),
                fontsize=10,
                ha='center',
                color='green')

# Chú thích văn bản tự do
ax.text(8, 0.3, 'Hàm dao động tắt dần', fontsize=12, 
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

ax.set_title('Annotate - Chú thích trên biểu đồ', fontsize=14, fontweight='bold')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.legend()
ax.grid(True, alpha=0.3)
plt.savefig('lesson3_annotate.png')
plt.show()

# Ví dụ 4: Kết hợp Tick, Legend và Annotate
print("\nVí dụ 4: Kết hợp đầy đủ")
np.random.seed(42)
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
sales_2023 = [120, 135, 150, 145, 160, 175, 170, 180, 165, 155, 145, 190]
sales_2024 = [130, 145, 165, 160, 175, 190, 185, 195, 180, 170, 160, 210]

fig, ax = plt.subplots(figsize=(14, 7))

# Vẽ biểu đồ
line1 = ax.plot(months, sales_2023, 'o-', linewidth=2, markersize=8, 
                label='Doanh số 2023', color='blue')
line2 = ax.plot(months, sales_2024, 's-', linewidth=2, markersize=8, 
                label='Doanh số 2024', color='red')

# Tùy chỉnh ticks
ax.set_xticks(range(len(months)))
ax.set_xticklabels(months, rotation=45, ha='right')
ax.set_yticks(range(100, 250, 25))
ax.tick_params(axis='both', labelsize=11)

# Chú giải đẹp
ax.legend(loc='upper left', fontsize=12, shadow=True, fancybox=True)

# Annotate điểm cao nhất
max_2024 = max(sales_2024)
max_month = months[sales_2024.index(max_2024)]
ax.annotate(f'Cao nhất: {max_2024}K',
            xy=(max_month, max_2024),
            xytext=(max_month, max_2024 + 15),
            arrowprops=dict(facecolor='red', arrowstyle='->', lw=2),
            fontsize=11,
            bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.8))

# Tiêu đề và nhãn
ax.set_title('Báo cáo Doanh số 2023-2024\n(Kết hợp Tick, Legend, Annotate)', 
             fontsize=14, fontweight='bold', pad=20)
ax.set_xlabel('Tháng', fontsize=12)
ax.set_ylabel('Doanh số (x1000 VND)', fontsize=12)
ax.grid(True, alpha=0.3, linestyle='--')

plt.tight_layout()
plt.savefig('lesson3_combined.png')
plt.show()

print("\n✓ Đã hoàn thành các ví dụ Lesson 3!")
