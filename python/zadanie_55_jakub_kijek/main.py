# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.11.04

import time


class LCG:
    def __init__(self, seed: int):
        self.state = seed
        self.a = 1103515245
        self.c = 12345
        self.m = 2**31

    def next(self) -> int:
        self.state = (self.a * self.state + self.c) % self.m
        return self.state

    def random(self) -> float:
        return self.next() / self.m

    def randint(self, low: int, high: int) -> int:
        return low + self.next() % (high - low + 1)


gen = LCG(int(time.time()))

print([gen.randint(1, 100) for _ in range(10)])
print([round(gen.random(), 3) for _ in range(5)])
