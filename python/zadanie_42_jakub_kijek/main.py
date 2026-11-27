# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.11.26

from collections import Counter


def build_codes(symbols: list[tuple[str, int]], prefix: str, codes: dict[str, str]):
    if len(symbols) == 1:
        codes[symbols[0][0]] = prefix or "0"
        return

    total = sum(n for _, n in symbols)
    best_i = 1
    best_diff = total

    for i in range(1, len(symbols)):
        left = sum(n for _, n in symbols[:i])
        diff = abs(total - 2 * left)

        if diff < best_diff:
            best_diff = diff
            best_i = i

    build_codes(symbols[:best_i], prefix + "0", codes)
    build_codes(symbols[best_i:], prefix + "1", codes)


def shannon_fano(text: str) -> dict[str, str]:
    symbols = sorted(Counter(text).items(), key=lambda x: x[1], reverse=True)
    codes: dict[str, str] = {}

    build_codes(symbols, "", codes)
    return codes


def encode(text: str, codes: dict[str, str]) -> str:
    return "".join(codes[c] for c in text)


def decode(bits: str, codes: dict[str, str]) -> str:
    reverse = {v: k for k, v in codes.items()}
    result = ""
    current = ""

    for b in bits:
        current += b
        if current in reverse:
            result += reverse[current]
            current = ""

    return result


text = input("text: ")
codes = shannon_fano(text)

for c, code in codes.items():
    print(f"{c!r}: {code}")

encoded = encode(text, codes)
print(f"encoded: {encoded}")
print(f"decoded: {decode(encoded, codes)}")
