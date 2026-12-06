import numpy as np

# print("=== 1. Arraylarni yaratish (random, rand) ===")
# a = np.random.rand(3, 4)
# b = np.random.randint(1, 10, (3, 4))
# print("Random rand:\n", a)
# print("Random int:\n", b)

# =========================================================

# print("\n=== 2. Array o'lchamini o'zgartirish (reshape) ===")
# c = np.arange(12)
# c_reshaped = c.reshape(3, 4)
# print("Asl:", c)
# print("3x4 shakl:\n", c_reshaped)

# =========================================================

# print("\n=== 3. O'rtacha, min, max (satr va ustun bo'yicha) ===")
# d = np.random.randint(1, 20, (4, 5))
# print("Array:\n", d)
#
# print("Satr bo'yicha o'rtacha:", np.mean(d, axis=1))
# print("Ustun bo'yicha o'rtacha:", np.mean(d, axis=0))
#
# print("Satr bo'yicha min:", np.min(d, axis=1))
# print("Ustun bo'yicha max:", np.max(d, axis=0))

# =========================================================

import numpy as np

y_true = np.array([2, 4, 6, 8, 10])

y_pred = np.array([2.1, 3.9, 5.8, 8.3, 9.7])

n = len(y_true)

mse = (1/n) * np.sum((y_pred - y_true) ** 2)

rmse = np.sqrt(mse)

mae = (1/n) * np.sum(np.abs(y_pred - y_true))

print("MSE =", mse)
print("RMSE =", rmse)
print("MAE =", mae)


# =========================================================

# print("\n=== 5. Aktivatsiya funksiyalari ===")
# x = np.array([-2, -1, 0, 1, 2])
#
# sigmoid = 1 / (1 + np.exp(-x))
#
# relu = np.maximum(0, x)
#
# tanh = np.tanh(x)
#
# print("x:", x)
# print("Sigmoid:", sigmoid)
# print("ReLU:", relu)
# print("Tanh:", tanh)

# =========================================================

print("\n=== 6. Arraylar usti amallar (+, -, *, /) ===")

v = np.array([10, 20])

A = np.array([[2, 4],
              [6, 8]])

B = np.array([[1, 2],
              [3, 4]])

print("\n(A + v) =\n", A + v)
print("\n(A - v) =\n", A - v)
print("\n(A * v) =\n", A * v)
print("\n(A / v) =\n", A / v)



# =========================================================

print("\n=== 7. Chiziqli regressiya (NumPy bilan) ===")

X = np.array([1, 2, 3, 4, 5])
y = np.array([2, 4, 6, 8, 10])

X_mat = np.c_[np.ones(len(X)), X]

theta = np.linalg.inv(X_mat.T @ X_mat) @ X_mat.T @ y

print("Model koeffitsiyentlari:", theta)

y_pred = X_mat @ theta
print("Bashorat qiymatlar:", y_pred)
