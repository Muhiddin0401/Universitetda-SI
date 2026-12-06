import numpy as np

# Funksiya: Y = 5X + 10
X = np.array([30, 50, 70, 90, 110])   # Uy maydoni (kv.m)
y = np.array([160, 260, 360, 460, 560])  # Narxi (ming $)
N = len(X)

a = np.random.rand()
b = np.random.rand()
L_rate = 0.0001
sikl = 150000

print(f"Boshlang'ich a={a}, b={b}")

for epoch in range(sikl):
    y_pred = a * X + b
    error = y_pred - y

    grad_a = (2/N) * np.sum(error * X)
    grad_b = (2/N) * np.sum(error)

    a -= L_rate * grad_a
    b -= L_rate * grad_b

    if epoch % 5000 == 0:
        loss = np.mean(error ** 2)
        print(f"Epoch {epoch}: a={a:.4f}, b={b:.4f}, Loss={loss:.4f}")

print("\nYakuniy topilgan parametrlar:")
print(f"a = {a}")
print(f"b = {b}")

x_test_1 = 80
x_test_2 = 60
y_test_1 = a * x_test_1 + b
y_test_2 = a * x_test_2 + b
print(f"\n80 kv.m uy uchun bashorat qilingan narx: {y_test_1:.2f} ming $")
print(f"\n60 kv.m uy uchun bashorat qilingan narx: {y_test_2:.2f} ming $")
