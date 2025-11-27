import matplotlib.pyplot as plt

years = [2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]
population = [92, 93, 94, 95, 96, 97, 98, 99, 100, 101]

fig, ax = plt.subplots()
ax.plot(years, population, color='blue', linestyle='-', marker='o', label='Dân số')

ax.set_title("Tăng trưởng dân số Việt Nam 2015–2024")
ax.set_xlabel("Năm")
ax.set_ylabel("Dân số (triệu người)")
ax.grid(True)
ax.legend()

plt.show()
