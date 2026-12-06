import numpy as np

x = np.array([2, 3, 5, 13, 8, 16, 11, 1, 9], dtype=float)
y = np.array([15, 28, 42, 64, 50, 90, 58, 8, 54], dtype=float)

m = np.sum((x - np.mean(x)) * (y - np.mean(y))) / np.sum((x - np.mean(x)) ** 2)
c = np.mean(y) - m * np.mean(x)

print(f"Natija: Y = {m.round(3)} * X + {c.round(3)}")