#!/usr/bin/env python3
"""
Part 2: reconstruct the light grid layout from the connection graph, then
determine the final coordinates of light ID 2026 using the anchor points.

Anchors (from problem statement):
  - light 1 -> (47, 30)
  - light 2 -> (29, 59)
  - light 3 -> (56, 35)
"""
from collections import deque
from pathlib import Path
import math


def build_graph(lines):
    nodes = {}
    for line in lines:
        line = line.strip()
        if not line or "-" not in line:
            continue
        a, rest = line.split("-", 1)
        a = a.strip()
        neigh = [x.strip() for x in rest.split(",") if x.strip()]
        if a not in nodes:
            nodes[a] = set()
        nodes[a].update(neigh)
        for n in neigh:
            if n not in nodes:
                nodes[n] = set()
            nodes[n].add(a)
    return nodes


def main():
    input_path = Path("2026/day06/input.txt")
    lines = input_path.read_text().splitlines()
    nodes = build_graph(lines)

    # Grid is k x k
    k = int(math.isqrt(len(nodes)))
    assert k * k == len(nodes), f"Expected square grid, got {len(nodes)} nodes"

    # Use part1's midpoint: in this puzzle the middle light id is 1591
    midpoint_node = "1591"
    mid_r, mid_c = k // 2, k // 2

    # Build a grid of node IDs
    grid = [[None] * k for _ in range(k)]
    grid[mid_r][mid_c] = midpoint_node

    # Assign the 4 orthogonal neighbors of the midpoint.
    # The order in the graph adjacency set is not guaranteed; we must try
    # all 4! permutations to find which one leads to a consistent full grid.
    mid_neigh = list(nodes[midpoint_node])
    assert len(mid_neigh) == 4

    from itertools import permutations

    def try_fill(assignment_up, assignment_left, assignment_down, assignment_right):
        g = [[None] * k for _ in range(k)]
        g[mid_r][mid_c] = midpoint_node
        g[mid_r - 1][mid_c] = assignment_up
        g[mid_r][mid_c - 1] = assignment_left
        g[mid_r + 1][mid_c] = assignment_down
        g[mid_r][mid_c + 1] = assignment_right
        known = {v for row in g for v in row if v is not None}

        # Iteratively fill unknown cells: a cell is fillable if all its
        # already-known orth neighbors in the grid correspond to graph neighbors
        # and exactly one candidate node (not yet placed) is adjacent in the graph
        # to every known neighbor node.
        for radius in range(1, k // 2 + 1):
            made_progress = True
            attempts = 0
            while made_progress and attempts < 20:
                attempts += 1
                made_progress = False
                for y in range(mid_r - radius, mid_r + radius + 1):
                    for x in range(mid_c - radius, mid_c + radius + 1):
                        if y < 0 or y >= k or x < 0 or x >= k:
                            continue
                        if g[y][x] is not None:
                            continue
                        # known neighbor node ids around (y,x)
                        kn = set()
                        for ny, nx in [(y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)]:
                            if 0 <= ny < k and 0 <= nx < k and g[ny][nx] is not None:
                                kn.add(g[ny][nx])
                        if not kn:
                            continue
                        # find candidates: not placed, and adjacent in graph to all kn
                        candidates = []
                        for nid in nodes:
                            if nid in known:
                                continue
                            if all(nb in nodes[nid] for nb in kn):
                                candidates.append(nid)
                        if len(candidates) == 1:
                            g[y][x] = candidates[0]
                            known.add(candidates[0])
                            made_progress = True
            # after attempts, check if fully filled
        return g, known

    final_grid = None
    for perm in permutations(mid_neigh):
        up, left, down, right = perm[0], perm[1], perm[2], perm[3]
        g, known = try_fill(up, left, down, right)
        if len(known) == k * k and all(g[y][x] is not None for y in range(k) for x in range(k)):
            final_grid = g
            break

    if final_grid is None:
        print("Failed to reconstruct the grid.")
        return

    # Find positions of anchors in our reconstructed grid
    pos = {}
    for y in range(k):
        for x in range(k):
            pos[final_grid[y][x]] = (y, x)

    # Now we have grid (r,c) for each node. We need to map (r,c) -> (X,Y) in the
    # final coordinate system using anchors:
    # 1 -> (47,30), 2 -> (29,59), 3 -> (56,35)
    # This is a combination of rotation/reflection (isometry) + translation.
    anchors = {"1": (47, 30), "2": (29, 59), "3": (56, 35)}

    def apply_iso(r, c, flip, rot):
        rr, cc = r, c
        if flip:
            cc = -cc
        for _ in range(rot):  # 90 deg ccw
            rr, cc = -cc, rr
        return rr, cc

    found = None
    for flip in [False, True]:
        for rot in range(4):
            # use anchor 1 to compute translation
            if "1" not in pos:
                continue
            r1, c1 = pos["1"]
            xr1, xc1 = apply_iso(r1, c1, flip, rot)
            tx = anchors["1"][0] - xr1
            ty = anchors["1"][1] - xc1
            ok = True
            for aid, (ax, ay) in anchors.items():
                if aid not in pos:
                    ok = False
                    break
                rr, cc = pos[aid]
                xrr, xcc = apply_iso(rr, cc, flip, rot)
                if (xrr + tx, xcc + ty) != (ax, ay):
                    ok = False
                    break
            if ok:
                found = (flip, rot, tx, ty)
                break
        if found:
            break

    if not found:
        print("Could not find isometry+translation matching anchors.")
        for aid in anchors:
            print(aid, pos.get(aid))
        return

    flip, rot, tx, ty = found
    if "2026" not in pos:
        print("2026 not found")
        return
    r, c = pos["2026"]
    xr, xc = apply_iso(r, c, flip, rot)
    fx, fy = xr + tx, xc + ty
    print(f"{fx},{fy}")


if __name__ == "__main__":
    main()
