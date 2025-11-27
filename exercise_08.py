import matplotlib.pyplot as plt

months = range(1, 13)
temp = [20, 22, 25, 28, 30, 32, 31, 30, 28, 26, 23, 21]
rain = [10, 15, 30, 120, 200, 250, 280, 220, 150, 80, 30, 15]

fig, ax = plt.subplots()
ax.plot(months, temp, color='red', linestyle='-', label='Nhiệt độ')
ax.scatter(months, rain, color='blue', s=80, label='Lượng mưa')

ax.set_title("Nhiệt độ và lượng mưa Hà Nội 2025")
ax.set_xlabel("Tháng")
ax.set_ylabel("Giá trị")
ax.legend()
ax.grid(True)

plt.show()
