import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

mu = np.array([2.0, 1.0])
Sigma = np.array([[9.0, 0], [0, 4.0]])

fig, ax = plt.subplots()
ax.set_aspect("equal", adjustable="box")
ax.set_xlim(-10, 110)
ax.set_ylim(-10, 110)
ax.grid(True)

scat, = ax.plot([], [], ".b")

def update(i):
    x, y = np.random.multivariate_normal(
        mu + [i, i], Sigma, 1000
    ).T
    scat.set_data(x, y)
    return scat,

ani = FuncAnimation(fig, update, frames=100, interval=50, blit=True)

ani.save("test.gif", writer="pillow")
plt.show()
