import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2 * np.pi, 200)
y1 = np.sin(x)
y2 = np.cos(x)

fig, ax = plt.subplots()
ax.plot(x, y1, color='blue', linestyle='-', label='sin(x)')
ax.plot(x, y2, color='red', linestyle='--', label='cos(x)')

ax.set_title("So sánh sin(x) và cos(x)")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()
ax.grid(True)

plt.show()
