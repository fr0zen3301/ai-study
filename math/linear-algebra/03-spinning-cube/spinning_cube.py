import matplotlib.pyplot as plt
import numpy as np
from itertools import product, combinations
from matplotlib.animation import FuncAnimation

# let Python find palette.py in the parent folder
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from palette import I_HAT, J_HAT, K_HAT, GRID_AFTER

corners = np.array(list(product([-1, 1], repeat=3))).T

edges = []
for a, b in combinations(range(8), 2):
    if np.sum(corners[:, a] != corners[:, b]) == 1:
        edges.append((a, b))


def rotate_x(t):
    """Turn by angle t around the x-axis. i-hat stays"""
    c, s = np.cos(t), np.sin(t)
    return np.array([[1, 0,  0],
                     [0, c, -s],
                     [0, s,  c]])


def rotate_y(t):
    """Turn by angle t around the y-axis. j-hat stays"""
    c, s = np.cos(t), np.sin(t)
    return np.array([[ c, 0, s],
                     [ 0, 1, 0],
                     [-s, 0, c]])


d = 4  # camera distance on the z-axis

def project(points):
    """3D points (3xN) to screen points, with perspective"""
    x, y, z = points
    scale = d / (d - z)
    return x * scale, y * scale


fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(-2.5, 2.5)
ax.set_ylim(-2.5, 2.5)
ax.set_aspect("equal")
ax.axis("off")

edge_lines = []
for _ in edges:
    edge_lines.append(ax.plot([], [], color=GRID_AFTER, lw=2)[0])

basis_lines = []
for color, name in [(I_HAT, "i-hat"), (J_HAT, "j-hat"), (K_HAT, "k-hat")]:
    basis_lines.append(ax.plot([], [], color=color, lw=3, label=name, zorder=3)[0])
ax.legend(loc="upper left", frameon=False)

frames = 120  # one full turn, so the GIF loops without a jump


def update(frame):
    t = 2 * np.pi * frame / frames
    R = rotate_y(t) @ rotate_x(t)  # rotate_x acts first, then rotate_y

    # move the 8 corners, then redraw each edge between its two corners
    x, y = project(R @ corners)
    for line, (a, b) in zip(edge_lines, edges):
        line.set_data([x[a], x[b]], [y[a], y[b]])

    # the columns of R are where i-hat, j-hat and k-hat landed
    tips_x, tips_y = project(R)
    for line, tx, ty in zip(basis_lines, tips_x, tips_y):
        line.set_data([0, tx], [0, ty])


anim = FuncAnimation(fig, update, frames=frames, interval=33)
anim.save("spinning-cube.gif", writer="pillow", fps=30, dpi=80)

plt.show()