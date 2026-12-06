import numpy as np
import pandas as pd

TARGET = "price_usd"
df = pd.read_csv("back_data.csv")
X = df.drop(columns=[TARGET]).values.astype(float)
y = df[[TARGET]].values.astype(float)

idx = np.random.permutation(len(df))
split = int(0.8 * len(df))
X_train, X_test = X[idx[:split]], X[idx[split:]]
y_train, y_test = y[idx[:split]], y[idx[split:]]

x_mean, x_std = X_train.mean(0), X_train.std(0)
y_mean, y_std = y_train.mean(), y_train.std()
Xtr = (X_train - x_mean) / x_std
Xte = (X_test - x_mean) / x_std
ytr = (y_train - y_mean) / y_std

n_features = X.shape[1]
hidden = 8
W1 = np.random.randn(n_features, hidden) * np.sqrt(2 / n_features)
b1 = np.zeros((1, hidden))
W2 = np.random.randn(hidden, 1) * np.sqrt(2 / hidden)
b2 = np.zeros((1, 1))
lr = 0.05
m = len(Xtr)

for epoch in range(2000):

    z1 = Xtr @ W1 + b1
    a1 = np.maximum(0, z1)
    out = a1 @ W2 + b2

    loss = np.mean((out - ytr) ** 2)

    d_out = 2 * (out - ytr) / m
    dW2 = a1.T @ d_out
    db2 = d_out.sum(axis=0, keepdims=True)

    d_a1 = d_out @ W2.T
    d_z1 = d_a1 * (z1 > 0)
    dW1 = Xtr.T @ d_z1
    db1 = d_z1.sum(axis=0, keepdims=True)

    W2 -= lr * dW2
    b2 -= lr * db2
    W1 -= lr * dW1
    b1 -= lr * db1

    if epoch % 200 == 0:
        print(f"epoch {epoch:4d} | loss = {loss:.4f}")

pred = (np.maximum(0, Xte @ W1 + b1) @ W2 + b2) * y_std + y_mean
mae = np.mean(np.abs(pred - y_test))
print(f"\nTest MAE: {mae:,.0f} $")
print(f"Misol: bashorat = {pred[0, 0]:,.0f} $, haqiqiy = {y_test[0, 0]:,.0f} $")