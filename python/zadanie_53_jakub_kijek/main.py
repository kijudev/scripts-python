# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.10.15

import cmath

z = complex(input("complex number (e.g. 5j): "))

print(f"arc length = {cmath.phase(z):.2f}")
