from collections import Counter
from pathlib import Path


def main():
    container_ids = Path("2026/day01/input1.txt").read_text().strip().split("\n")

    counter = Counter()
    for id in container_ids:
        counter[id] += 1

    top_n = [int(pair[0]) for pair in counter.most_common(3)]
    print(top_n[0] * top_n[1] * top_n[2])


if __name__ == "__main__":
    main()
