# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.11.04

import random


def shuffle(items: list) -> list:
    items = items[:]

    for i in range(len(items) - 1, 0, -1):
        j = random.randint(0, i)
        items[i], items[j] = items[j], items[i]

    return items


items = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(f"{items=}")
print(f"shuffled: {shuffle(items)}")
