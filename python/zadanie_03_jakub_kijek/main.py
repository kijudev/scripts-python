# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

import math
import random


def calc_pi(n: int) -> float:
    num = 0

    for _ in range(n):
        x = random.random()
        y = random.random()

        if math.hypot(x, y) <= 1:
            num += 1

    return (num / n) * 4


pi = calc_pi(1000)
print(f"{pi=}")
