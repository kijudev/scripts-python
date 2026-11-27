# @author Jakub Kijek, Informatyka, sem. 3, gr. 2
# @date 2026.11.04


def gauss(a: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    m = [a[i][:] + [b[i]] for i in range(n)]

    for i in range(n):
        if m[i][i] == 0:
            for r in range(i + 1, n):
                if m[r][i] != 0:
                    m[i], m[r] = m[r], m[i]
                    break

        for r in range(i + 1, n):
            factor = m[r][i] / m[i][i]

            for c in range(i, n + 1):
                m[r][c] -= factor * m[i][c]

    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = m[i][n]

        for j in range(i + 1, n):
            s -= m[i][j] * x[j]

        x[i] = s / m[i][i]

    return x


a = [[2.0, 1.0, -1.0], [-3.0, -1.0, 2.0], [-2.0, 1.0, 2.0]]
b = [8.0, -11.0, -3.0]

print(f"x = {gauss(a, b)}")
