# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07


def get_number(prompt: str) -> int | float | complex:
    while True:
        text = input(prompt)

        for kind in (int, float, complex):
            try:
                return kind(text)
            except ValueError:
                pass

        print("that is not a number, try again")


num = get_number("number: ")
print(f"{num=}, type: {type(num).__name__}")
