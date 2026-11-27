# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

from pathlib import Path

DIR = Path(__file__).parent

letters = input("letters to count: ").lower()

with open(DIR / "tekstwejsciowy.txt") as f:
    text = f.read().lower()

for letter in letters:
    print(f"{letter}: {text.count(letter)}")
