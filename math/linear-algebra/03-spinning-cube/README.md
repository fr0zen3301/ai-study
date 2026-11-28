# 03-spinning-cube: transformations in 3D

![spinning cube](spinning-cube.gif)

## Transformations in 3D

### 3D works the same way as 2D

In 01 every vector was a recipe with two steps, i-hat and j-hat. 3D adds a third step, k-hat = (0, 0, 1). In my pictures x points right, y points up, and z points out of the screen toward me. The vector v = (2, 1, 3) means: take i-hat 2 times, j-hat 1 time and k-hat 3 times, and add them.

A transformation is still decided by where the basis arrows land. There are three of them now, so the matrix has three columns of three numbers, and `M @ v` follows v's recipe with the moved arrows.

### Following the recipe in 3D

The lesson's example:

```
M = [ 0  0.5  -0.5 ]
    [ 0  0.5   1   ]
    [ 1  0     0.5 ]
```

v = (1, 0, -2), so I take the first column once, the second zero times and the third -2 times:

```
 1 × (0, 0, 1) + 0 × (0.5, 0.5, 0) + (-2) × (-0.5, 1, 0.5)
= (0, 0, 1)    + (0, 0, 0)         + (1, -2, -1)
= (1, -2, 0)
```

Each scaled column keeps all three of its numbers. I add the results top with top, middle with middle and bottom with bottom, so three columns give one vector with three numbers.

### A cube is 8 corners

My cube goes from -1 to 1 on every axis. Its corners are all the ways to fill three places with -1 or 1, like (1, -1, 1), which gives 2 × 2 × 2 = 8 corners. Two corners share an edge when they differ in exactly one coordinate, and there are 12 such pairs.

To move the cube I move only the 8 corners and draw the edges between them again. This is the two-endpoint trick from 01, and it works for the same reason: a linear transformation keeps straight lines straight.

### Rotating around an axis

A spinning cube is a cube rotated a little more on every frame. In 3D a rotation turns around an axis, and the axis is the one line that doesn't move.

The lesson's example turns space 90° around the y-axis. j-hat lies on that axis, so it stays. i-hat lands on (0, 0, -1) and k-hat lands on (1, 0, 0):

```
Ry = [ 0  0  1 ]
     [ 0  1  0 ]
     [-1  0  0 ]
```

Around the z-axis, k-hat stays, and i-hat and j-hat turn in the flat x-y plane like the photo in 02. A 90° turn sends i-hat to (0, 1, 0) and j-hat to (-1, 0, 0):

```
Rz = [ 0 -1  0 ]
     [ 1  0  0 ]
     [ 0  0  1 ]
```

The top-left 2×2 block is the matrix from 02. The extra row and column only say that z is left alone.

For any angle t around z, i-hat moves along a circle to (cos t, sin t, 0) and j-hat to (-sin t, cos t, 0). Around x and y it works the same way: the axis arrow stays and the other two turn in their plane. The cube spins because the code builds these matrices with a slightly bigger t on every frame.

### Two rotations in a row

My cube turns around two axes at once, so every frame does two rotations. Doing A first and B second is one matrix, `B @ A`. It reads right to left like f(g(x)), so the matrix next to the vector acts first.

The columns of `B @ A` are still where the arrows land, now after both moves. To get the first column, I move i-hat with A, which gives A's first column, and then move that result with B.

### The order matters

Take Rx, the 90° turn around the x-axis, and Ry from above, and follow i-hat:

- Rx first: i-hat lies on the x-axis, so Rx leaves it at (1, 0, 0). Then Ry sends it to (0, 0, -1).
- Ry first: Ry sends i-hat to (0, 0, -1). Then Rx turns that into (0, 1, 0).

The two orders give different results, so `Ry @ Rx` and `Rx @ Ry` are different matrices. This is what's new compared to 2D. In 2D every rotation turns around the same point, the origin, so two rotations end in the same place in either order. In 3D they can turn around different axes.

You can try it with a phone. Lay it flat on a table, screen up. Tip it 90° to the left so the screen faces left, then spin it 90° flat on the table. Start over and do it the other way: spin first, then tip it left. Only the second try ends with the screen facing left.

### Putting 3D on a flat screen

The screen is 2D, so after rotating, every corner has to go from three numbers to two. That's another transformation, from 3D down to 2D, the kind the lesson asks about in its final puzzle.

The simplest version drops z:

```
P = [ 1  0  0 ]
    [ 0  1  0 ]
```

P has three columns because three arrows go in, and each column has two numbers because the result is 2D. i-hat lands on (1, 0), j-hat on (0, 1), and k-hat on (0, 0), so depth gets squashed flat. It's still linear, and it shows the cube the way it would look from very far away.

### Perspective

Close things look bigger. To get that, I divide by the distance to the camera, which sits on the z-axis at distance d:

```
x_screen = x × d / (d - z)
y_screen = y × d / (d - z)
```

A corner closer to me has a bigger z, so d - z is smaller and the corner is drawn bigger.

This one is not linear. With d = 4, the point (1, 0, 1) lands at x = 4/3. If the recipe from 01 held, doubling the point to (2, 0, 2) would double that to 8/3, but it lands at x = 4. z sits in the fraction, so scaling the point also changes how much it gets stretched.

Perspective keeps the origin in place and keeps straight lines straight, so drawing edges between the moved corners still works. It breaks the third rule from 01: cube edges that are parallel and point away from me lean toward each other on the screen, like train tracks meeting at the horizon.

## How the code works

### Shared colors

The colors come from `palette.py`, the same as in 01 and 02. I added `K_HAT = "tab:purple"` for the third arrow. The cube edges use the blue from the moved grids.

### How to read the animation

- Blue lines are the 12 edges of the cube after the rotation and the perspective.
- Green, red and purple lines start at the center of the cube and end where i-hat, j-hat and k-hat landed. They are the columns of R, so they turn with the cube.
- Edges closer to me are drawn bigger. That's the perspective from the concept section.

### Corners with `product`

`product([-1, 1], repeat=3)` lists every way to fill three places with -1 or 1, as 8 tuples like `(-1, -1, 1)`. `np.array` turns them into an 8×3 array with one corner per row, and `.T` flips it to 3×8 so each corner is a column. That's the same layout as `points` in 02, so `R @ corners` moves all 8 corners at once.

### Edges with `combinations`

`combinations(range(8), 2)` gives every pair of corner numbers once, 28 pairs in total. `corners[:, a] != corners[:, b]` compares the two corners coordinate by coordinate and gives three True/False values. `np.sum` counts True as 1, so the sum is the number of coordinates that differ. A pair with exactly one difference is an edge, and 12 of the 28 pairs pass.

### Rotation matrices

`rotate_x` and `rotate_y` are written column by column: each column is where i-hat, j-hat or k-hat lands after a turn by t. `rotate_x` keeps i-hat as its first column, and `rotate_y` keeps j-hat as its middle column. `np.round(rotate_y(np.pi / 2))` gives the Ry matrix from the 90° example above.

### One matrix per frame

`update` turns the frame number into an angle with `t = 2 * np.pi * frame / frames`, which runs from 0 to just under a full turn. Then it builds `R = rotate_y(t) @ rotate_x(t)`. `rotate_x` sits next to the vector, so it acts first.

Each frame applies R to the original corners, and R depends only on the frame number. Both rotations finish exactly one full turn after 120 frames, so the frame after the last one would be frame 0 again. That's why the GIF loops without a jump.

### `project`

`x, y, z = points` splits a 3×N array into its three rows: all the x values, all the y values and all the z values. `scale` is then worked out for every point at once, with no loop.

`d = 4` is bigger than any z the cube can reach. The corners are at most √3, about 1.73, from the center, so `d - z` never gets to zero.

`project(R)` uses the same function on R. R is 3×3, so it holds three points, and those points are the landed i-hat, j-hat and k-hat. The result is the screen position of each arrow tip.

### Lines are made once and moved every frame

Before the animation starts, I make 12 empty edge lines and 3 empty arrow lines with `ax.plot([], [])`. `plot` returns a list of lines, and `[0]` takes the one line in it. Inside `update`, `set_data` moves each line to its new position. If `update` called `ax.plot` instead, every frame would add 15 new lines on top of the old ones.

`zip(edge_lines, edges)` walks through the lines and the edges together, so line number n is always drawn between the two corners of edge number n.

### FuncAnimation

`FuncAnimation` calls `update(frame)` for frame = 0, 1, ..., 119. `interval` is the number of milliseconds between frames in the window, and `fps` in `anim.save` sets the speed of the GIF. `anim.save` runs through every frame once and writes them to `spinning-cube.gif` with Pillow, and `plt.show()` then plays the animation in a window.

The animation is stored in `anim` even though the code never uses that name again. Without a variable holding it, Python deletes the animation before it runs.

### Plot settings

- The limits are set once, outside `update`, so the view doesn't rescale between frames. On screen the corners never get farther than about 1.9 from the center, so ±2.5 leaves room.
- `set_aspect("equal")` keeps the cube from looking stretched, as in 02.
- `axis("off")` hides the ticks. The colored arrows show the cube's own axes instead.
- `zorder=3` puts the arrows on top of the edges, which sit at the default 2.