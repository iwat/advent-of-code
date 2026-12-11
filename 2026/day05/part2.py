import collections
import re
from pathlib import Path
from typing import Self


class Calc:
    def __init__(self, val):
        self.val = val

    def press(self, button) -> Self:
        new_val = self.calc(button)
        if new_val <= 9999:
            self.val = new_val
        return self

    def calc(self, button) -> int:
        m = re.match(r"\[([*/])?(\d)\]", button)
        if m:
            match m.group(1):
                case None:
                    return self.val * 10 + int(m.group(2))
                case "*":
                    return self.val * int(m.group(2))
                case "/":
                    return self.val // int(m.group(2))
                case _:
                    raise ValueError(m.groups())

        m = re.match(r"\[(\d)->(\d)\]", button)
        if m:
            return int(f"{self.val}".replace(m.group(1), m.group(2)))

        if button == "[oct]":
            return int(f"{self.val:o}")
        if button == "[bksp]":
            return self.val // 10

        raise ValueError(button)


def main():
    buttons = Path("2026/day05/input.txt").read_text().strip().split(" ")
    known_results = {0:set()}
    queue = collections.deque()
    for b in buttons:
        queue.append((0, b))
    while queue:
        val, button = queue.popleft()
        if val not in known_results:
            known_results[val] = set()
        if button in known_results[val]:
            continue
        new_val = Calc(val).press(button).val
        known_results[val].add(button)
        if new_val in known_results:
            continue
        for b in buttons:
            queue.append((new_val, b))
    print(sum(known_results.keys()))


if __name__ == "__main__":
    main()
