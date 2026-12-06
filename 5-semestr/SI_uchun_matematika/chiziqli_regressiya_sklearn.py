# import numpy as np
#
# x = np.linspace(0, 9, 10)
# k, b = 20, 3
# y = k * x + b
# print(y)

# import matplotlib.pyplot as plt
#
# x = np.linspace(0, 14, 15)
# k, b = 2, 10
# y = -(k*x + b)
# plt.plot(x, y, label=f"y = {k}x + {b}")
# plt.axhline(0, color="black", lw=2)
# plt.axvline(0, color="black", lw=2)
# plt.legend()
# plt.grid(True)
# plt.show()

from sklearn.linear_model import LinearRegression
import numpy as np

X = np.array([[1],[2],[3],[4]])
y = np.array([2,4,6,8])

model = LinearRegression()
model.fit(X, y)

print("Slope:", model.coef_)
print("Intercept:", model.intercept_)