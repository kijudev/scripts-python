# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.14

import itertools
from pathlib import Path

DIR = Path(__file__).parent

genders = ["Kobieta", "Mężczyzna"]
colors = ["biały", "czarny", "zielony", "czerwony", "niebieski", "żółty", "szary"]
sizes = ["XXL", "XL", "L", "M", "S", "XS"]

combinations = itertools.product(genders, colors, sizes)

for i, (gender, color, size) in enumerate(combinations, start=1):
    with open(DIR / f"metka_{i}.txt", "w") as f:
        f.write(f"płeć: {gender}\nkolor: {color}\nrozmiar: {size}\n")

print(f"created {len(genders) * len(colors) * len(sizes)} labels")
