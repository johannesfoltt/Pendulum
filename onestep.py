import numpy as np
from matplotlib import pyplot as plt

def stepwise(step, x_0, dx_0, T, delta_t):
    point = [x_0, dx_0]
    for t in range(T*int(np.round(1 / delta_t))):
        yield point
        point = step(point, delta_t)

def pendulum_step(point, delta_t):
    return [point[0] + point[1]*delta_t, point[1] + (-9.81)*np.sin(point[0]) * delta_t]

points = stepwise(pendulum_step, 0.5*np.pi, -0.5, 5, 0.00001)
x,y = zip(*points)

plt.xlim(-4,4)
plt.ylim(-10,10)
plt.plot(x,y)

plt.show()