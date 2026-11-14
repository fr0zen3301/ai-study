import matplotlib.pyplot as plt
import numpy as np

# let Python find palette.py in the parent folder
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parent.parent))
from palette import I_HAT, J_HAT, VECTOR, GRID_BEFORE, GRID_AFTER, faded

fig, ax = plt.subplots(figsize=(9, 7), layout="constrained")

M = np.array([[1, 3], [-2, 0]])
v = np.array([-1, 2])
n = 6

ax.set_xlim(-n, n)
ax.set_ylim(-n, n)

# vertical lines
for x in range(-n, n + 1):
    ax.plot([x, x], [-n, n], color=GRID_BEFORE)
    p1 = np.array([x, -n])
    p2 = np.array([x, n])
    q1 = M @ p1
    q2 = M @ p2
    ax.plot([q1[0], q2[0]], [q1[1], q2[1]], color=GRID_AFTER, alpha=0.5, linewidth=1.5, zorder=3) 

# horizontal lines
for y in range(-n, n + 1):
    ax.plot([-n, n], [y, y], color=GRID_BEFORE)
    p1 = np.array([-n, y])
    p2 = np.array([n, y])
    q1 = M @ p1
    q2 = M @ p2
    ax.plot([q1[0], q2[0]], [q1[1], q2[1]], color=GRID_AFTER, alpha=0.5, linewidth=1.5, zorder=3)

ax.set_aspect("equal")

# i-hat and j-hat before the move (faded) and after (solid)
# the faded ones go on top, because j-hat lands on the x-axis right where i-hat starts
ax.quiver(0, 0, 1, 0, label="i-hat", angles="xy", scale_units="xy", scale=1, color=faded(I_HAT), zorder=6)
ax.quiver(0, 0, 0, 1, label="j-hat", angles="xy", scale_units="xy", scale=1, color=faded(J_HAT), zorder=6)
ax.quiver(0, 0, *M[:, 0], label="M @ i-hat", angles="xy", scale_units="xy", scale=1, color=I_HAT, zorder=4)
ax.quiver(0, 0, *M[:, 1], label="M @ j-hat", angles="xy", scale_units="xy", scale=1, color=J_HAT, zorder=4)

# drawing v
ax.quiver(0, 0, *v, label="v", angles="xy", scale_units="xy", scale=1, color=faded(VECTOR), zorder=5)
ax.quiver(0, 0, *(M @ v), label="M @ v", angles="xy", scale_units="xy", scale=1, color=VECTOR, zorder=5)

print(v, M @ v)

ax.legend(loc="upper right", bbox_to_anchor=(-0.12, 1)) 
plt.savefig("grid.png", bbox_inches="tight")

plt.show()
