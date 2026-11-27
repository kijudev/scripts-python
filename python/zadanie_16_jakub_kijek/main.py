# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

import statistics
from pathlib import Path

DIR = Path(__file__).parent

with open(DIR / "input.txt") as f:
    nums = [int(x) for x in f.read().split()]

print(f"{nums=}")
print(f"sum: {sum(nums)}")
print(f"mean: {statistics.mean(nums)}")
print(f"median: {statistics.median(nums)}")
