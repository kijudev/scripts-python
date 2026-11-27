# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.11.27

from collections import Counter


def huffman(text: str) -> dict[str, str]:
    nodes = [(n, {c: ""}) for c, n in Counter(text).items()]

    if len(nodes) == 1:
        return {c: "0" for c in nodes[0][1]}

    while len(nodes) > 1:
        nodes.sort(key=lambda x: x[0])
        n1, codes1 = nodes.pop(0)
        n2, codes2 = nodes.pop(0)

        merged = {}

        for c, code in codes1.items():
            merged[c] = "0" + code

        for c, code in codes2.items():
            merged[c] = "1" + code

        nodes.append((n1 + n2, merged))

    return nodes[0][1]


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
codes = huffman(text)

for c, code in codes.items():
    print(f"{c!r}: {code}")

encoded = encode(text, codes)
print(f"encoded: {encoded}")
print(f"decoded: {decode(encoded, codes)}")
