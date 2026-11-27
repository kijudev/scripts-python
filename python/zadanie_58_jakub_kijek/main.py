# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.15

NUMERALS = [
    (1000, "M"),
    (900, "CM"),
    (500, "D"),
    (400, "CD"),
    (100, "C"),
    (90, "XC"),
    (50, "L"),
    (40, "XL"),
    (10, "X"),
    (9, "IX"),
    (5, "V"),
    (4, "IV"),
    (1, "I"),
]


def to_roman(n: int) -> str:
    result = ""

    for value, symbol in NUMERALS:
        while n >= value:
            result += symbol
            n -= value

    return result


n = int(input("number (1-3999): "))

if not 1 <= n <= 3999:
    print("number must be between 1 and 3999")
else:
    print(f"{n} = {to_roman(n)}")
