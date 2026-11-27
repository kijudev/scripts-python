# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

from pathlib import Path

DIR = Path(__file__).parent

with open(DIR / "tekstdostatystyki.txt") as f:
    text = f.read()

with open(DIR / "wersaliki.txt", "w") as f:
    f.write(text.upper())
