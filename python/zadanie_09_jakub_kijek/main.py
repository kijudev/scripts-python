# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.07

items_a = [42, True, False]
items_a.append("meaning of everything")
items_a.append([True, False])
items_a.append(42.42)
items_a.append("Functional programming is better")

items_b = [420, True, False]
items_b.append("meaning of everything")
items_b.append([True, False])
items_b.append(420.420)
items_b.append("Object oriented programming is not better")


for a, b in zip(items_a, items_b):
    print(f"{a!r} == {b!r}: {a == b}")

print(f"lists are equal: {items_a == items_b}")
