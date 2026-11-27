# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

from pathlib import Path

DIR = Path(__file__).parent

num = input("number: ")

with open(DIR / "wyjsciezadanie.txt", "w") as f:
    for _ in range(7):
        print(*[num] * 5, sep="\t", file=f)
