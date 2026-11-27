# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

from pathlib import Path

DIR = Path(__file__).parent

with open(DIR / "danezadanie.txt") as f:
    num = int(f.read())

with open(DIR / "liczbykonwertowane.txt", "w") as f:
    print(num, hex(num), oct(num), sep="\n", file=f)
