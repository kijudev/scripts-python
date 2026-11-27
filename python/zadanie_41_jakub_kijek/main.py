# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.11.04


def caesar(text: str, shift: int) -> str:
    result = ""

    for c in text:
        if c.isupper():
            result += chr((ord(c) - ord("A") + shift) % 26 + ord("A"))
        elif c.islower():
            result += chr((ord(c) - ord("a") + shift) % 26 + ord("a"))
        else:
            result += c

    return result


def encrypt(text: str, shift: int) -> str:
    return caesar(text, shift)


def decrypt(text: str, shift: int) -> str:
    return caesar(text, -shift)


text = input("text: ")
shift = int(input("shift: "))

encrypted = encrypt(text, shift)
print(f"encrypted: {encrypted}")
print(f"decrypted: {decrypt(encrypted, shift)}")
