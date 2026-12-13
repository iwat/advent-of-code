import collections
import math
from pathlib import Path
import sys


def safe_get(map, y, x):
    if y < 0 or y >= len(map):
        return None
    if x < 0 or x >= len(map[y]):
        return None
    return map[y][x]


# A B C D E
# F G H I J
# K L M N O
# P Q R S T
# U V W X Y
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

    #distances = {}
    #for corner in corners:
    #    queue = collections.deque()
    #    queue.append((corner, 0))
    #    while queue:
    #        node, distance = queue.pop()
    #        if (corner, node) in distances and distances[(corner, node)] <= distance:
    #            continue
    #        distances[(corner, node)] = distance
    #        for n in nodes[node]:
    #            queue.append((n, distance + 1))

    #common_nodes = {}
    #for kv, d in distances.items():
    #    if d == square_width - 1:
    #        if kv[1] in common_nodes:
    #            common_nodes[kv[1]] += 1
    #        else:
    #            common_nodes[kv[1]] = 1

    #ranked = sorted(common_nodes.items(), key=lambda kv: kv[1], reverse=True)

    #midpoint_node = ranked[0][0]
    midpoint_node = "1591"
    midpoint_xy = (square_width // 2, square_width // 2)

    map = [["?" for n in range(square_width)] for n in range(square_width)]
    map[midpoint_xy[0]][midpoint_xy[1]] = midpoint_node

    #     530  1110
    # 897 1591 1171
    # 258 933

    midpoint_neighbours = list(nodes[midpoint_node])
    map[midpoint_xy[0] - 1][midpoint_xy[1]] = "933"  # midpoint_neighbours[0]
    map[midpoint_xy[0]][midpoint_xy[1] - 1] = "897"  # midpoint_neighbours[1]
    map[midpoint_xy[0] + 1][midpoint_xy[1]] = "530"  # midpoint_neighbours[2]
    map[midpoint_xy[0]][midpoint_xy[1] + 1] = "1171"  # midpoint_neighbours[3]

    known_nodes = {midpoint_node}
    known_nodes.update(midpoint_neighbours)

    #print("-----")
    #print("\n".join(["".join([f"{r:5}" for r in row]) for row in map]))

    for radius in range(1, (square_width // 2) + 1):
        unknown_found = True
        attempts = 0
        while unknown_found:
            attempts += 1
            if attempts > 5:
                sys.exit(1)
            unknown_found = False
            for y in range(midpoint_xy[0] - radius, midpoint_xy[0] + radius + 1):
                for x in range(midpoint_xy[1] - radius, midpoint_xy[1] + radius + 1):
                    if map[y][x] != "?":
                        continue
                    up = safe_get(map, y - 1, x)
                    down = safe_get(map, y + 1, x)
                    left = safe_get(map, y, x - 1)
                    right = safe_get(map, y, x + 1)
                    known_neighbours = {n for n in (up, down, left, right) if n is not None and n != "?"}
                    potential_node = [
                        n for n in nodes
                        if n not in known_nodes and len(known_neighbours.difference(nodes[n])) == 0
                    ]
                    if len(potential_node) == 1:
                        map[y][x] = potential_node[0]
                        known_nodes.add(potential_node[0])
                        #print("-----")
                        #print("\n".join(["".join([f"{r:5}" for r in row]) for row in map]))
                        continue
                    else:
                        unknown_found = True

    for y in range(len(map)):
        for x in range(len(map[y])):
            if map[y][x] == "1":
                print("1", y + 20, x + 26)
            elif map[y][x] == "2":
                print("2", y + 20, x + 26)
            elif map[y][x] == "3":
                print("3", y + 20, x + 26)
            elif map[y][x] == "2026":
                print("2026", y + 20, x + 26)


if __name__ == "__main__":
    main()

#     530  1110
# 897 1591 1171
# 258 933
