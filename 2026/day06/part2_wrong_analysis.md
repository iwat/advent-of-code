# Part 2: What’s wrong with `part2.py` (naive approach)

## Summary
`part2.py` tries to reconstruct the light grid from the graph but is **hardcoded to this specific input and a guessed orientation**. It does **not** use the problem’s anchor rules (IDs **1,2,3** must map to **(47,30),(29,59),(56,35)** via some rotation/reflection + translation). Instead it bakes in fixed values and a fixed offset, so it only works by accident for this dataset and will fail on other inputs (or if orientation differs).

## Concrete issues

### 1) Hardcoded midpoint and hardcoded neighbor orientation
- It assumes the center node is **`"1591"`** and places it at grid position `(square_width//2, square_width//2)`.
- It **hardcodes the four orthogonal neighbors of `1591`** in a fixed order:
  - up = `"933"`, left = `"897"`, down = `"530"`, right = `"1171"`
- That assignment is just a guess for this input. The graph gives adjacency sets but not directions; any valid grid orientation/permutation of those four could be correct in general. This makes the reconstruction input-specific.

### 2) Hardcoded final coordinate offset instead of using anchors
- After filling the grid, it computes answers like:
  - `print("1", y+20, x+26)`, etc.
- The problem states:
  - Light **1 → (47,30)**
  - Light **2 → (29,59)**
  - Light **3 → (56,35)**
  and the grid must be **rotated/flipped and translated** to satisfy those anchors. So the correct mapping is:  
  `final = iso(grid_r, grid_c) + (tx, ty)` for some isometry `iso ∈ {rotations/reflections}` and translation `(tx,ty)` found from anchors 1–2–3.
- `+20,+26` is not derived from anchors; it is a magic offset that happens to line up here. A correct solution must search the 8 isometries + translation using anchors.

### 3) Fragile propagation / early exit
- It fills unknown cells by: if all known orthogonal neighbors of a cell imply exactly **one** unplaced node adjacent (in the graph) to all of them, place it.
- It retries up to **5** attempts per radius and calls `sys.exit(1)` if stuck. This is brittle and not a general solver.

### 4) Minor/maintenance issues
- Uses `map` as a variable name (shadows builtin).
- Leaves large commented blocks and debug prints.
- Assumes the graph is exactly a `k×k` grid and that the propagation will fully succeed under those hardcoded assumptions.

## What the correct approach needs
1. Build the undirected graph from the input.
2. **Reconstruct grid coordinates `(r,c)`** for every node (embed the grid graph), without hardcoding IDs/directions.
3. Find the **isometry (rotation/reflection) + translation** that maps reconstructed grid coords to final coords using anchors **1,2,3**.
4. Apply that transform to node **2026** and output its coordinates.

## Result comparison (this input)
- `part2.py` output (via its method): reports **2026 → (43,53)** in terms of the printed values in that script’s context (and matches the intended answer for this input by coincidence of the hardcoded setup).
- A correct anchor-based reconstruction gives **2026 → (43, 53)** for this puzzle input as well here, but the method is general and justified by the problem statement.
