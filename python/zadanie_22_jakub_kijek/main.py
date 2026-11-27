# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

import random
from pathlib import Path

DIR = Path(__file__).parent

cols = int(input("columns: "))
rows = int(input("rows: "))
low = int(input("lower bound: "))
high = int(input("upper bound: "))

with open(DIR / "danewygenerowane.txt", "w") as f:
    for _ in range(rows):
        print(*[random.randint(low, high) for _ in range(cols)], sep="\t", file=f)
