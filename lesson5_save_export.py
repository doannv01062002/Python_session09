"""
Lesson 5: Lưu biểu đồ — savefig, dpi, định dạng
"""

import matplotlib.pyplot as plt
import numpy as np
import os

# Tạo thư mục để lưu các file export
output_dir = 'exported_charts'
if not os.path.exists(output_dir):
    os.makedirs(output_dir)
    print(f"✓ Đã tạo thư mục: {output_dir}")

# Tạo biểu đồ mẫu
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)

fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(x, y1, 'b-', linewidth=2, label='sin(x)')
ax.plot(x, y2, 'r--', linewidth=2, label='cos(x)')
ax.set_title('Ví dụ về Lưu biểu đồ', fontsize=14, fontweight='bold')
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.legend()
ax.grid(True, alpha=0.3)

# Ví dụ 1: Lưu với định dạng PNG (mặc định)
print("\nVí dụ 1: Lưu file PNG")
plt.savefig(f'{output_dir}/chart_default.png')
print(f"✓ Đã lưu: {output_dir}/chart_default.png")

# Ví dụ 2: Lưu với DPI khác nhau (độ phân giải)
print("\nVí dụ 2: Lưu với DPI khác nhau")
dpis = [72, 150, 300]
for dpi in dpis:
    filename = f'{output_dir}/chart_dpi_{dpi}.png'
    plt.savefig(filename, dpi=dpi)
    size = os.path.getsize(filename) / 1024  # KB
    print(f"✓ DPI={dpi}: {filename} - Kích thước: {size:.1f} KB")

# Ví dụ 3: Lưu với các định dạng khác nhau
print("\nVí dụ 3: Lưu với nhiều định dạng")
formats = ['png', 'jpg', 'pdf', 'svg', 'eps']
for fmt in formats:
    filename = f'{output_dir}/chart.{fmt}'
    try:
        plt.savefig(filename, format=fmt, dpi=150)
        size = os.path.getsize(filename) / 1024  # KB
        print(f"✓ {fmt.upper()}: {filename} - Kích thước: {size:.1f} KB")
    except Exception as e:
        print(f"✗ Lỗi khi lưu {fmt}: {e}")

# Ví dụ 4: Lưu với transparent background
print("\nVí dụ 4: Lưu với nền trong suốt")
plt.savefig(f'{output_dir}/chart_transparent.png', transparent=True, dpi=150)
print(f"✓ Đã lưu với nền trong suốt: {output_dir}/chart_transparent.png")

# Ví dụ 5: Lưu với bbox_inches='tight' (cắt bỏ khoảng trắng thừa)
print("\nVí dụ 5: Lưu với bbox_inches='tight'")
plt.savefig(f'{output_dir}/chart_tight.png', bbox_inches='tight', dpi=150)
print(f"✓ Đã lưu với bbox_inches='tight': {output_dir}/chart_tight.png")

plt.close()

# Ví dụ 6: Lưu biểu đồ chất lượng cao cho xuất bản
print("\nVí dụ 6: Biểu đồ chất lượng cao cho xuất bản")
fig, ax = plt.subplots(figsize=(12, 8))

# Vẽ dữ liệu
x = np.linspace(0, 10, 100)
y1 = np.sin(x)
y2 = np.cos(x)
y3 = np.sin(x) * np.cos(x)

ax.plot(x, y1, 'b-', linewidth=2.5, label='sin(x)')
ax.plot(x, y2, 'r-', linewidth=2.5, label='cos(x)')
ax.plot(x, y3, 'g-', linewidth=2.5, label='sin(x)·cos(x)')

ax.set_title('High Quality Chart for Publication', fontsize=16, fontweight='bold')
ax.set_xlabel('X axis', fontsize=14)
ax.set_ylabel('Y axis', fontsize=14)
ax.legend(fontsize=12, loc='best', framealpha=0.9)
ax.grid(True, alpha=0.3, linestyle='--')
ax.tick_params(labelsize=12)

# Lưu với chất lượng cao
plt.savefig(f'{output_dir}/publication_quality.png', 
            dpi=300, 
            bbox_inches='tight',
            facecolor='white',
            edgecolor='none')
print(f"✓ Đã lưu biểu đồ chất lượng cao (300 DPI)")

# Lưu thêm PDF và SVG cho in ấn
plt.savefig(f'{output_dir}/publication_quality.pdf', bbox_inches='tight')
plt.savefig(f'{output_dir}/publication_quality.svg', bbox_inches='tight')
print(f"✓ Đã lưu thêm PDF và SVG cho in ấn")

plt.close()

# Ví dụ 7: So sánh kích thước file với các tham số khác nhau
print("\nVí dụ 7: So sánh kích thước file")
fig, ax = plt.subplots(figsize=(10, 6))
x = np.linspace(0, 10, 100)
ax.plot(x, np.sin(x), 'b-', linewidth=2)
ax.set_title('Comparison Chart')
ax.grid(True)

configs = [
    {'dpi': 72, 'bbox_inches': None, 'transparent': False},
    {'dpi': 150, 'bbox_inches': None, 'transparent': False},
    {'dpi': 300, 'bbox_inches': None, 'transparent': False},
    {'dpi': 150, 'bbox_inches': 'tight', 'transparent': False},
    {'dpi': 150, 'bbox_inches': 'tight', 'transparent': True},
]

print("\n" + "="*70)
print(f"{'Cấu hình':<40} {'Kích thước (KB)':<15}")
print("="*70)

for i, config in enumerate(configs):
    filename = f'{output_dir}/comparison_{i}.png'
    plt.savefig(filename, **config)
    size = os.path.getsize(filename) / 1024
    
    config_str = f"DPI={config['dpi']}, "
    config_str += f"tight={config['bbox_inches']=='tight'}, "
    config_str += f"trans={config['transparent']}"
    
    print(f"{config_str:<40} {size:>10.1f} KB")

print("="*70)
plt.close()

# Ví dụ 8: Lưu nhiều biểu đồ trong một file PDF (multi-page)
print("\nVí dụ 8: Lưu nhiều biểu đồ vào một file PDF")
from matplotlib.backends.backend_pdf import PdfPages

with PdfPages(f'{output_dir}/multi_page_report.pdf') as pdf:
    # Trang 1
    fig1, ax1 = plt.subplots(figsize=(10, 6))
    ax1.plot(x, np.sin(x), 'b-', linewidth=2)
    ax1.set_title('Page 1: Sin Function', fontsize=14, fontweight='bold')
    ax1.grid(True)
    pdf.savefig(fig1, bbox_inches='tight')
    plt.close(fig1)
    
    # Trang 2
    fig2, ax2 = plt.subplots(figsize=(10, 6))
    ax2.plot(x, np.cos(x), 'r-', linewidth=2)
    ax2.set_title('Page 2: Cos Function', fontsize=14, fontweight='bold')
    ax2.grid(True)
    pdf.savefig(fig2, bbox_inches='tight')
    plt.close(fig2)
    
    # Trang 3
    fig3, ax3 = plt.subplots(figsize=(10, 6))
    ax3.plot(x, np.tan(x), 'g-', linewidth=2)
    ax3.set_ylim(-5, 5)
    ax3.set_title('Page 3: Tan Function', fontsize=14, fontweight='bold')
    ax3.grid(True)
    pdf.savefig(fig3, bbox_inches='tight')
    plt.close(fig3)
    
    # Thêm metadata
    d = pdf.infodict()
    d['Title'] = 'Multi-page Report'
    d['Author'] = 'Python Matplotlib'
    d['Subject'] = 'Demo lưu nhiều trang PDF'
    d['Keywords'] = 'Matplotlib, PDF, Python'

print(f"✓ Đã lưu báo cáo 3 trang: {output_dir}/multi_page_report.pdf")

# Ví dụ 9: Lưu với pad_inches (khoảng đệm)
print("\nVí dụ 9: Lưu với pad_inches khác nhau")
fig, ax = plt.subplots(figsize=(8, 6))
ax.plot(x, np.sin(x), 'b-', linewidth=2)
ax.set_title('Pad Inches Example')
ax.grid(True)

pads = [0, 0.1, 0.3, 0.5]
for pad in pads:
    filename = f'{output_dir}/chart_pad_{pad}.png'
    plt.savefig(filename, bbox_inches='tight', pad_inches=pad, dpi=100)
    size = os.path.getsize(filename) / 1024
    print(f"✓ pad_inches={pad}: {size:.1f} KB")

plt.close()

# Tổng kết
print("\n" + "="*70)
print("TỔNG KẾT:")
print("="*70)
print("✓ Đã tạo các ví dụ về lưu biểu đồ")
print(f"✓ Tất cả file được lưu trong thư mục: {output_dir}/")
print("\nCác định dạng phổ biến:")
print("  • PNG: Dùng cho web, độ phân giải tốt")
print("  • JPG: Kích thước nhỏ, phù hợp cho ảnh")
print("  • PDF: Vector, dùng cho in ấn và tài liệu")
print("  • SVG: Vector, dùng cho web và chỉnh sửa")
print("  • EPS: Vector, dùng cho xuất bản khoa học")
print("\nCác DPI khuyến nghị:")
print("  • 72-96 DPI: Hiển thị trên màn hình")
print("  • 150 DPI: Bản trình chiếu, web chất lượng cao")
print("  • 300 DPI: In ấn, xuất bản chuyên nghiệp")
print("  • 600+ DPI: In ấn chất lượng rất cao")
print("="*70)

print("\n✓ Đã hoàn thành các ví dụ Lesson 5!")

# Hiển thị danh sách file đã tạo
print(f"\nDanh sách file trong {output_dir}/:")
for file in sorted(os.listdir(output_dir)):
    filepath = os.path.join(output_dir, file)
    size = os.path.getsize(filepath) / 1024
    print(f"  • {file:<40} {size:>8.1f} KB")
