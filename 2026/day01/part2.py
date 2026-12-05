import math
from dataclasses import dataclass
from pathlib import Path
from typing import Self


@dataclass
class CounterNode:
    freq: int
    ids: list[str]
    prev: Self | None = None
    next: Self | None = None

    def __repr__(self) -> str:
        if self.prev and self.next:
            return f"{self.freq} [{self.prev.freq}//{self.next.freq}]"
        elif self.next:
            return f"{self.freq} [_//{self.next.freq}]"
        elif self.prev:
            return f"{self.freq} [{self.prev.freq}//_]"
        else:
            return f"{self.freq} [_//_]"


def main():
    container_ids = Path("2026/day01/input1.txt").read_text().strip().split("\n")

    lowest_node: CounterNode | None = None
    counter_nodes: dict[int, CounterNode]= {}
    container_freq = {}
    for id in container_ids:
        if id in container_freq:
            old_freq = container_freq[id]
            new_freq = old_freq + 1
            container_freq[id] = new_freq

            old_node = counter_nodes[old_freq]
            old_node.ids.remove(id)

            if new_freq in counter_nodes:
                counter_nodes[new_freq].ids.append(id)
            else:
                new_node = CounterNode(new_freq, [id])
                counter_nodes[new_freq] = new_node
                if old_node.next:
                    old_node.next.prev = new_node
                new_node.next = old_node.next
                new_node.prev = old_node
                old_node.next = new_node

            if not old_node.ids:  # deferred deletion
                if old_node.prev:
                    old_node.prev.next = old_node.next
                if old_node.next:
                    old_node.next.prev = old_node.prev
                if old_node == lowest_node:
                    lowest_node = old_node.next
                del counter_nodes[old_freq]
        else:
            container_freq[id] = 1
            if 1 in counter_nodes:
                counter_nodes[1].ids.append(id)
            else:
                new_node = CounterNode(1, [id])
                counter_nodes[1] = new_node
                if lowest_node:
                    new_node.next = lowest_node
                    lowest_node.prev = new_node
                lowest_node = new_node

    bottom_3 = []

    if lowest_node:
        print(lowest_node)
        print(lowest_node.ids)
        bottom_3.extend(lowest_node.ids)

        if len(bottom_3) < 3 and lowest_node.next:
            print(lowest_node.next)
            print(lowest_node.next.ids)
            bottom_3.extend(lowest_node.next.ids)

            if len(bottom_3) < 3 and lowest_node.next.next:
                print(lowest_node.next.next)
                print(lowest_node.next.next.ids)
                bottom_3.extend(lowest_node.next.next.ids)

    print([int(id) for id in bottom_3])
    print(math.prod([int(id) for id in bottom_3]))


if __name__ == "__main__":
    main()
