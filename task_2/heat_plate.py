import time

import matplotlib.pyplot as plt
import numpy as np
from IPython.display import clear_output

n_x = 51
n_y = 51
k = 0.1
number_of_steps = 100
visualization_step = 5

delta_x = 1 / (n_x - 1)
delta_y = 1 / (n_y - 1)

delta_t = min(delta_x, delta_y) ** 2 / (4 * k)

x = np.linspace(0, 1, n_x)
y = np.linspace(0, 1, n_y)

x, y = np.meshgrid(x, y)

sigma = 0.05

u = np.exp(-((x - 0.5) ** 2 + (y - 0.5) ** 2) / (2 * sigma**2))

u[0, :] = 0
u[-1, :] = 0
u[:, 0] = 0
u[:, -1] = 0

u = u / (u.sum() * delta_x * delta_y)

mu = k * delta_t / delta_x**2


def update_u(u):
    u_new = np.zeros((n_y, n_x))

    for i in range(1, n_y - 1):
        for j in range(1, n_x - 1):
            u_new[i, j] = u[i, j] + mu * (u[i + 1, j] + u[i - 1, j] + u[i, j + 1] + u[i, j - 1] - 4 * u[i, j])

    return u_new


for step in range(1, number_of_steps + 1):
    u = update_u(u)

    if step % visualization_step == 0:
        clear_output(wait=True)
        plt.imshow(u, cmap="hot")
        plt.show()
        time.sleep(0.1)
