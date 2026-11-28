import matplotlib.colors as mcolors

I_HAT = "tab:green"
J_HAT = "tab:red"
K_HAT = "tab:purple"
VECTOR = "tab:orange"
GRID_AFTER = "tab:blue"
GRID_BEFORE = "lightgray"

def faded(color):
    return tuple(0.4 * c + 0.6 for c in mcolors.to_rgb(color))
