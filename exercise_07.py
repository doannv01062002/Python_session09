import matplotlib.pyplot as plt

products = ["Áo", "Quần", "Giày", "Túi", "Mũ", "Tất"]
sales = [150, 120, 200, 90, 65, 80]

fig, ax = plt.subplots()
bars = ax.bar(products, sales, color='green', edgecolor='black')

for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2, height, str(height),
            ha='center', va='bottom', color='white', fontweight='bold')

ax.set_title("Doanh số bán hàng tháng 10/2025")
plt.show()
