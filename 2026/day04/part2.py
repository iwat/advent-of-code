from pathlib import Path


def main():
    input = Path("2026/day04/input.txt").read_text().strip().replace("\n", "").split("\n")
    total = 0
    for line in input:
        for batch_size in range(1, len(line) + 1):
            pattern = list(line[0:batch_size])
            bad_batch_size = False
            for offset in range(batch_size, len(line), batch_size):
                current = line[offset:offset + batch_size]
                print(batch_size, offset, "".join(pattern), "vs", current)
                for i in range(min(len(pattern), len(current))):
                    if pattern[i] != current[i]:
                        if pattern[i] == "?":
                            pattern[i] = current[i]
                        elif current[i] == "?":
                            pass
                        else:
                            print(batch_size, offset, "BAD")
                            bad_batch_size = True
                            break
                if bad_batch_size:
                    break
            if not bad_batch_size:
                print(batch_size, "BINGO")
                total += batch_size
                break
    print(total)


if __name__ == "__main__":
    main()
