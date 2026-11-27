# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.11.04

import statistics
import subprocess
import sys
import time
from datetime import date
from pathlib import Path

DIR = Path(__file__).parent
SORT_DIR = DIR.parent / "zadanie_38_jakub_kijek"

names = ["bąbelkowe", "wstawianie", "quick sort"]
runs = 10

lines = [
    "RAPORT ALGORYTMÓW SORTOWANIA",
    "NAZWA -- LICZBA SORTOWANYCH PLIKÓW -- ŚREDNI CZAS -- ODCHYLENIE STANDARDOWE",
]

for i, name in enumerate(names, 1):
    script = SORT_DIR / f"zadanie_38_{i}_jakub_kijek.py"
    times = []

    for _ in range(runs):
        start = time.perf_counter()
        subprocess.run([sys.executable, script])
        times.append((time.perf_counter() - start) * 1000)

    mean = statistics.mean(times)
    stdev = statistics.stdev(times)
    lines.append(f"{i}. {name} -- {runs} -- {mean:.2f} [ms] -- {stdev:.2f} [ms]")

with open(DIR / f"raport_{date.today()}.txt", "w") as f:
    f.write("\n".join(lines) + "\n")

print("\n".join(lines))
