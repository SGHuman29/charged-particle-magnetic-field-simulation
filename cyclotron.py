import numpy as np
import matplotlib.pyplot as plt

plt.ion()

xmin, xmax = 0, 10
ymin, ymax = 0, 5

q = -1.6 * 10**(-19)
B = 100
m = 9.1 * 10**(-31)
omega = (q * B) / m

dt = 0.01/omega
N = 15

x = np.random.uniform(0.1, 0.15, N)
y = np.random.uniform(2.5, 3.5, N)

r = np.random.uniform(1, 5, N)
theta = np.random.uniform(np.pi/3, (np.pi/6)*5, N)

v = omega * r
vx = v * np.cos(theta)
vy = v * np.sin(theta)


fig, ax = plt.subplots(figsize=(8,4))
ax.set_xlim(xmin, xmax)
ax.set_ylim(ymin, ymax)
ax.set_title("Cyclotrons")


colors = plt.cm.hsv(np.linspace(0,1,N))


lines = [ax.plot([], [], lw=1, color=colors[i])[0] for i in range(N)]


xs = [[] for _ in range(N)]
ys = [[] for _ in range(N)]

all_x = []
all_y = []
for _ in range(3000):

    # Lorentz force: qvB
    axx =  omega * vy
    ayy = -omega * vx

    vx += axx * dt
    vy += ayy * dt

    x += vx * dt
    y += vy * dt
    all_x.extend(x)
    all_y.extend(y)

    hit_x = (x < xmin) | (x > xmax)
    hit_y = (y < ymin) | (y > ymax)

    vx[hit_x] *= -1
    vy[hit_y] *= -1

    for i in range(N):
        xs[i].append(x[i])
        ys[i].append(y[i])
        lines[i].set_data(xs[i], ys[i])

    plt.pause(0.001)

plt.ioff()
plt.show()

H, xedges, yedges = np.histogram2d(
    all_x, all_y,
    bins=100,
    range=[[xmin, xmax], [ymin, ymax]]
)
plt.figure(figsize=(8,4))
plt.imshow(
    H.T,
    origin='lower',
    extent=[xmin, xmax, ymin, ymax],
    aspect='auto'
)

plt.colorbar(label="Visit density")
plt.title("Position Probability Map")
plt.show()