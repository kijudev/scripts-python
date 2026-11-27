# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.08

from pathlib import Path

DIR = Path(__file__).parent

base = int(input("base: "))
count = int(input("count: "))

with open(DIR / "output.txt", "w") as file:
    file.write("| licznik | suma |\n")
    file.write("|---------|------|\n")
    file.writelines(f"| {i:<7} | {(base * i):<4} |\n" for i in range(count))
