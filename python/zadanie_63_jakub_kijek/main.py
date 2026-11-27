# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.15


def absolute(x: float) -> float:
    return x if x >= 0 else -x


x = float(input("number: "))

print(f"|{x}| = {absolute(x)}")
