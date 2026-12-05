from pathlib import Path

PATTERN = list("roygbv")
WEIGHT = {c:n for n,c in enumerate(PATTERN[1:] + PATTERN[0:1])}

def distance(from_c, to_c):
    if from_c == to_c:
        return len(PATTERN)
    else:
        from_pos = PATTERN.index(from_c)
        to_pos = PATTERN.index(to_c)
        return (to_pos - from_pos + len(PATTERN)) % len(PATTERN)


def main():
    input = list(Path("2026/day02/input.txt").read_text().strip())

    input = sorted(input, key=lambda x: WEIGHT[x], reverse=True)
    print(input)

    steps = 0
    pos = "r"
    for c in input:
        d = distance(pos, c)
        steps += d
        #print(pos, "->", c, d, steps)
        pos = c
    print(steps)


if __name__ == "__main__":
    main()
