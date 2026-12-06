import numpy as np

X, Y = [], []

with open("nuqtalar.txt", "r", encoding="utf-8") as f:
    for qator in f:
        qator = qator.strip()
        if qator:
            sonlar = list(map(float, qator.split()))
            if sonlar[-1] == 1:
                X.append(sonlar[:len(sonlar) - 1])
            else:
                Y.append(sonlar[:len(sonlar) - 1])
qobiq = []
X, Y = np.array(X), np.array(Y)

for x in X:
    y_near = Y[np.argmin(np.linalg.norm(Y - x, axis=1))]
    x_near = X[np.argmin(np.linalg.norm(X - y_near, axis=1))]
    qobiq.append(tuple(x_near))
for y in Y:
    x_near = X[np.argmin(np.linalg.norm(X - y, axis=1))]
    y_near = Y[np.argmin(np.linalg.norm(Y - x_near, axis=1))]
    qobiq.append(tuple(y_near))

print("Qobiq nuqtalar:\n", np.unique(qobiq, axis=0))