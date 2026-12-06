import numpy as np
c = float(input("c ni kiriting: "))
d = float(input("d ni kiriting: "))
n1 = 20
n2 = 100
def tarapetsiya_integrali(f, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = f(x)
    return (h / 2) * (y[0] + 2 * np.sum(y[1:-1]) + y[-1])

f1 = lambda x: np.arctan(x) ** 2
I1 = tarapetsiya_integrali(f1, c, d, n1)

f2 = lambda x: np.sin(np.exp(10 * x))
I2 = tarapetsiya_integrali(f2, 0, np.pi, n2)

print(f"1-integral natijasi: {I1:.6f}")
print(f"2-integral natijasi: {I2:.6f}")
