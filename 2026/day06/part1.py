import collections
import math
from pathlib import Path


def main():
    lines = Path("2026/day06/input.txt").read_text().strip().split("\n")
    nodes: dict[str, set[str]] = {}
    corners = set()
    for line in lines:
        point_a, other_points = line.split("-")
        other_points = other_points.split(",")

        if point_a not in nodes:
            nodes[point_a] = set()
        nodes[point_a].update(other_points)

        if len(nodes[point_a]) <= 2:
            corners.add(point_a)
        elif point_a in corners:
            corners.remove(point_a)

        for p in other_points:
            if p not in nodes:
                nodes[p] = set()
            nodes[p].add(point_a)

            if len(nodes[p]) <= 2:
                corners.add(p)
            elif p in corners:
                corners.remove(p)

    square_width = math.isqrt(len(nodes))

    distances = {}
    for corner in corners:
        queue = collections.deque()
        queue.append((corner, 0))
        while queue:
            node, distance = queue.pop()
            if (corner, node) in distances and distances[(corner, node)] <= distance:
                continue
            distances[(corner, node)] = distance
            for n in nodes[node]:
                queue.append((n, distance + 1))

    common_nodes = {}
    for kv, d in distances.items():
        if d == square_width - 1:
            if kv[1] in common_nodes:
                common_nodes[kv[1]] += 1
            else:
                common_nodes[kv[1]] = 1

    ranked = sorted(common_nodes.items(), key=lambda kv: kv[1], reverse=True)
    print(ranked[0][0])


if __name__ == "__main__":
    main()
