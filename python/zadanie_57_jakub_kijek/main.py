# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.15

import random
from pathlib import Path

DIR = Path(__file__).parent


def random_item(filename: Path) -> str:
    with open(filename) as f:
        items = [line.strip() for line in f if line.strip()]

    return random.choice(items)


print(random_item(DIR / "input.txt"))
