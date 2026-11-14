# 01-grid-warp: linear transformations

![grid](grid.png)

## Linear transformations

A transformation is a function: it takes a vector in and gives a vector out. It moves every point in space, and the grid is a way to watch a lot of points move at once. Linear transformations are a special kind, and the sections below show what makes them special.

### What a vector's coordinates mean

Coordinates are a recipe. i-hat is the arrow (1, 0), one step right, and j-hat is the arrow (0, 1), one step up. The vector v = (-1, 2) means: take i-hat -1 times, take j-hat 2 times, and add them. You end up 1 step left and 2 steps up.

### What a transformation changes

A transformation changes the basic steps. In the lesson's example, i-hat lands on (1, -2) and j-hat lands on (3, 0). These two new positions are the transformation itself. Written as columns, they are the matrix:

```
M = [ 1  3 ]
    [-2  0 ]
```

The coordinates of v stay the same. (-1, 2) is still the recipe "-1 times i-hat plus 2 times j-hat". The arrows in that recipe have moved, so v lands somewhere new:

```
-1 × (1, -2) + 2 × (3, 0) = (-1, 2) + (6, 0) = (5, 2)
```

Every vector is built from i-hat and j-hat, so knowing where those two land tells you where every vector lands. This only works because the transformation is linear, which the next section explains.

### What makes it linear

A transformation is linear when the recipe still works after the move. If v is "-1 times i-hat plus 2 times j-hat", it lands on "-1 times where i-hat landed plus 2 times where j-hat landed". For any transformation T, in symbols:

```
T(a × i-hat + b × j-hat) = a × T(i-hat) + b × T(j-hat)
```

This is the rule I used above to get (5, 2). Every matrix follows it, and it's why two arrows are enough to describe the whole transformation.

You can see it on the grid:

- the origin stays where it is
- straight lines stay straight
- parallel lines stay parallel and evenly spaced

### Two transformations that are not linear

The first one pushes every point up by x²: T(x, y) = (x, y + x²). i-hat (1, 0) lands on (1, 1), and j-hat (0, 1) stays at (0, 1). If the recipe worked, v = (-1, 2) would land on:

```
-1 × (1, 1) + 2 × (0, 1) = (-1, -1) + (0, 2) = (-1, 1)
```

Moving v directly gives (-1, 2 + (-1)²) = (-1, 3), so the recipe is wrong here, and knowing where i-hat and j-hat land isn't enough. On the grid the horizontal lines bend into U shapes, which is also why the two-endpoint trick in the code only works for linear transformations.

The second one shifts every point 1 step right: T(x, y) = (x + 1, y). Lines stay straight and parallel, but the origin moves. The origin is "0 times i-hat plus 0 times j-hat", so the recipe says it stays at (0, 0), and the shift sends it to (1, 0). A neural network layer computes `W @ x + b`, and the `+ b` is this kind of shift, so a layer is linear plus a shift. That combination is called affine.

### What M @ v computes

`M @ v` follows v's recipe with the new arrows. It multiplies each column of M by the matching coordinate of v and adds the results.

```python
M = np.array([[1, 3], [-2, 0]])
v = np.array([-1, 2])
print(M @ v)  # [5 2]
```

### Why move every point instead of one vector?

A transformation is a rule, like a function in code, and a function is written to work for any input. Real programs use it the same way:

- rotating a photo applies the same rule to every pixel
- a 3D game moves every corner of every object each frame
- a neural network layer applies its weight matrix to every input it receives

### Where the matrix comes from

The transformation is whatever matrix you are working with, so it is always written down somewhere. In graphics, the programmer picks it ("rotate by 30 degrees"). In a neural network, training finds it: the weight matrix starts random, and learning adjusts it until the transformation is useful.

## How the code works

### Shared colors

The colors come from `palette.py` in the `linear-algebra` folder, so every lesson uses the same ones: green for i-hat, red for j-hat, orange for the vector, blue for the moved grid and light gray for the original. `faded()` mixes a color with white to make the "before" version of an arrow. Python only looks for imports next to the script, so the first lines add the parent folder to `sys.path` before `from palette import ...`.

### How to read the picture

- Gray lines are the grid before the move. Blue lines are the same grid after M.
- The old vertical lines became the flat blue lines, and the old horizontal lines became the slanted ones.
- Faded green and red are i-hat and j-hat. Solid green and red are M @ i-hat = (1, -2) and M @ j-hat = (3, 0), where they landed. These are the columns of M.
- Faded orange is v = (-1, 2). Solid orange is M @ v = (5, 2).

Count in blue cells instead of gray ones. M @ v is 1 step back along solid green and 2 steps along solid red, the same recipe (-1, 2) that v has in the gray grid. The blue grid keeps the origin in place, keeps lines straight, and keeps parallel lines parallel and evenly spaced. That is what "What makes it linear" describes.

### Why transforming two endpoints is enough

A linear transformation keeps straight lines straight. To find where a grid line goes, I move its two ends with M and draw a new line between them. `plot` takes the x values first and the y values second.

```python
p1 = np.array([x, -n])
p2 = np.array([x, n])
q1 = M @ p1
q2 = M @ p2
ax.plot([q1[0], q2[0]], [q1[1], q2[1]], color=GRID_AFTER)
```

### What angles, scale_units and scale do in quiver

`quiver` was made for drawing many small arrows, such as wind maps, so by default it resizes arrows to look tidy. These three settings turn that off and draw each arrow at its true size on the grid:

- `angles="xy"`: the arrow points from (x, y) to (x + dx, y + dy) in grid coordinates
- `scale_units="xy"`: length is measured in grid units
- `scale=1`: no shrinking, because the drawn length is the vector's length divided by `scale`

### What zorder does

`zorder` decides which drawing sits on top. Higher numbers are drawn later and cover lower ones. Lines from `plot` sit at 2 by default. In this plot the transformed grid uses 3, M @ i-hat and M @ j-hat use 4, v and M @ v use 5, and the faded i-hat and j-hat use 6. The faded ones sit on top because M @ j-hat lies along the x-axis, right over the original i-hat.