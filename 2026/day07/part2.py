import re
from pathlib import Path

import sympy as sp

SEARCHES = ["X"]
PATTERN_AT = re.compile(r"(\w+) is at (\d+),(\d+)")
PATTERN_BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")
PATTERN_REL = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")

def main():
    consts = {}
    equations = []

    def x_symb(name):
        return sp.symbols(f"x_{name}")

    def y_symb(name):
        return sp.symbols(f"y_{name}")

    for line in Path("2026/day07/input.txt").read_text().strip().split("\n"):
        m = PATTERN_AT.match(line)
        if m:
            consts[x_symb(m.group(1))] = int(m.group(2))
            consts[y_symb(m.group(1))] = int(m.group(3))
            continue
        m = PATTERN_BETWEEN.match(line)
        if m:
            point1 = m.group(1)
            point2 = m.group(2)
            point3 = m.group(3)
            equations.append(sp.Eq((x_symb(point2) + x_symb(point3)) / 2, x_symb(point1)))
            equations.append(sp.Eq((y_symb(point2) + y_symb(point3)) / 2, y_symb(point1)))
            continue
        m = PATTERN_REL.match(line)
        if m:
            point1 = m.group(1)
            point2 = m.group(4)
            equations.append(sp.Eq(x_symb(point2) + int(m.group(2)), x_symb(point1)))
            equations.append(sp.Eq(y_symb(point2) + int(m.group(3)), y_symb(point1)))
            continue
        raise ValueError(line)

    print("-----")
    print(consts)

    print("-----")
    print(equations)

    print("-----")
    subbed_eqs = [eq.subs(consts) for eq in equations]
    print(subbed_eqs)

    print("-----")
    sols = sp.solve(subbed_eqs, dict=True)
    print(sols)
    if sols:
        for s in SEARCHES:
            print(f"{s}:", "(", sols[0][x_symb(s)], ",", sols[0][y_symb(s)], ")")

if __name__ == "__main__":
    main()
