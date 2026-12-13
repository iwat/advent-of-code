import collections
import re
from pathlib import Path

PATTERN_AT = re.compile(r"(\w+) is at (\d+),(\d+)")
PATTERN_BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")
PATTERN_REL = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")

def main():
    nodes = {}
    for line in Path("2026/day07/input.txt").read_text().strip().split("\n"):
        m = PATTERN_AT.match(line)
        if m:
            nodes[m.group(1)] = { "loc": (int(m.group(2)), int(m.group(3))), "deps": set() }
            continue
        m = PATTERN_BETWEEN.match(line)
        if m:
            nodes[m.group(1)] = { "between": (m.group(2), m.group(3)), "deps": {m.group(2), m.group(3)} }
            continue
        m = PATTERN_REL.match(line)
        if m:
            nodes[m.group(1)] = { "rel": (int(m.group(2)), int(m.group(3)), m.group(4)), "deps": {m.group(4)} }
            continue
        raise ValueError(line)

    print("-----")
    for k, v in nodes.items():
        print(k, v)

    if "SHOVEL" not in nodes:
        raise ValueError("no SHOVEL")

    queue = collections.deque()
    queue.append("SHOVEL")
    while queue:
        node_name = queue.pop()
        node = nodes[node_name]
        if "loc" in node:
            continue

        deps = []
        for dep in node["deps"]:
            if "loc" not in nodes[dep]:
                deps.append(dep)

        if deps:
            queue.append(node_name)
            for d in deps:
                queue.append(d)
        else:
            if "rel" in node:
                rel_node = nodes[node["rel"][2]]
                rel_loc = rel_node["loc"]
                node["loc"] = (rel_loc[0] + node["rel"][0], rel_loc[1] + node["rel"][1])
            elif "between":
                node_a_loc = nodes[node["between"][0]]["loc"]
                node_b_loc = nodes[node["between"][1]]["loc"]
                node["loc"] = ((node_a_loc[0] + node_b_loc[0]) // 2, (node_a_loc[1] + node_b_loc[1]) // 2)
            else:
                raise ValueError(node)

    print("-----")
    for k, v in nodes.items():
        print(k, v)

    print("-----")
    print(nodes["SHOVEL"])


if __name__ == "__main__":
    main()
