import numpy as np

data = np.loadtxt("data.txt", dtype=int)
X, y = data[:, :-1], data[:, -1]


n_train = int(0.7 * len(X))
X_train, y_train = X[:n_train], y[:n_train]
X_test, y_test = X[n_train:], y[n_train:]

print(f"Train: {len(X_train)} ta | Test: {len(X_test)} ta")


class Perceptron:
    def __init__(self, epoch=1000):
        self.epoch = epoch

    def fit(self, X, y):
        self.w = np.zeros(X.shape[1], dtype=float)
        self.b = 0.0
        y_t = np.where(y == 2, 1, -1)

        for epoch_num in range(self.epoch):
            errors = 0
            for xi, t in zip(X, y_t):
                z = xi @ self.w + self.b
                pred = 1 if z >= 0 else -1
                if pred != t:
                    self.w += t * xi
                    self.b += t
                    errors += 1
            if errors == 0:
                print(f"To'g'ri vazn {epoch_num + 1}-siklda topildi")
                break

    def predict(self, x):
        z = x @ self.w + self.b
        return 2 if z >= 0 else 1


model = Perceptron()
model.fit(X_train, y_train)

preds = np.array([model.predict(x) for x in X_test])
accuracy = np.sum(preds == y_test)/len(preds) * 100

print(f"Test aniqligi: {accuracy:.1f}%")
print("Vaznlar:", model.w)
