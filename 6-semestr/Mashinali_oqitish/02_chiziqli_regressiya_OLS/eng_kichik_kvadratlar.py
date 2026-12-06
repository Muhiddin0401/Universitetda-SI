import numpy as np

x = np.array([2, 3, 5, 13, 8, 16, 11, 1, 9], dtype=float)
y = np.array([15, 28, 42, 64, 50, 90, 58, 8, 54], dtype=float)

x_mean = np.mean(x)
y_mean = np.mean(y)

print(x_mean)
print(y_mean)

x_dev = x - x_mean
y_dev = y - y_mean

print(x_dev)
print(y_dev)

xy = x_dev * y_dev
x2 = x_dev * x_dev

print(xy)
print(x2)

xy_sum = np.sum(xy)
x2_sum = np.sum(x2)

print(xy_sum)
print(x2_sum)

m = xy_sum / x2_sum
c = y_mean - m * x_mean

print(m)
print(c)

print(f"Natija: Y = {m.round(2)} * X + {c.round(2)}")

x = int(input("Yangi obyekt: "))
print(f"X {x} bo'lganda Y={m*x+c} ga teng")