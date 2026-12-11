import re
from pathlib import Path
from typing import Self


class Calc:
    def __init__(self):
        self.val = 0

    def press(self, button) -> Self:
        m = re.match(r"\[([*/])?(\d)\]", button)
        if m:
            match m.group(1):
                case None:
                    self.val = self.val * 10 + int(m.group(2))
                case "*":
                    self.val = self.val * int(m.group(2))
                case "/":
                    self.val = self.val // int(m.group(2))
                case _:
                    raise ValueError(m.groups())
            return self

        m = re.match(r"\[(\d)->(\d)\]", button)
        if m:
            self.val = int(f"{self.val}".replace(m.group(1), m.group(2)))
            return self

        if button == "[oct]":
            self.val = int(f"{self.val:o}")
            return self
        if button == "[bksp]":
            self.val = self.val // 10
            return self

        raise ValueError(button)


def main():
    buttons = Path("2026/day05/input.txt").read_text().strip().split(" ")
    known_results = set()
    for x in buttons:
        known_results.add(Calc().press(x).val)
        for y in buttons:
            known_results.add(Calc().press(x).press(y).val)
            for z in buttons:
                known_results.add(Calc().press(x).press(y).press(z).val)
    print(known_results)
    print(sum(known_results))



if __name__ == "__main__":
    main()
