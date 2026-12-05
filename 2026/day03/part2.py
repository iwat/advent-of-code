from pathlib import Path


def main():
    input = Path("2026/day03/input.txt").read_text().strip()
    input = input.split("\n")
    input = [list(line) for line in input]
    width = len(input[0])
    height = len(input)
    squares = 0
    for x in range(width - 1):
        for y in range(height - 1):
            for size in range(1, min(width - x, height - y)):
                for rotate in range(size):
                    if (input[y][x + rotate] == "#" and
                        input[y + rotate][x + size] == "#" and
                        input[y + size][x + size - rotate] == "#" and
                        input[y + size - rotate][x] == "#"):
                        squares += 1

    print(squares)


if __name__ == "__main__":
    main()
