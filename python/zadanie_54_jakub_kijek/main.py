# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.15

from fractions import Fraction

text = input("decimal number: ")

fraction = Fraction(text).limit_denominator()

print(fraction)
