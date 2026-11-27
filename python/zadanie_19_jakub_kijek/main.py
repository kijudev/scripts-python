# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

import random
from pathlib import Path

DIR = Path(__file__).parent

low = int(input("lower bound: "))
high = int(input("upper bound: "))
filename = input("file with a list: ") or DIR / "input.txt"

with open(filename) as f:
    items = [line.strip() for line in f if line.strip()]

num = random.randint(low, high)
item = random.choice(items)

with open(DIR / "wynikzadanie.txt", "w") as f:
    f.write(f"{num}\n{item}\n")

print(f"{num=}, {item=}")
