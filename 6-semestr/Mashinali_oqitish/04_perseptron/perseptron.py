import numpy as np

data = np.loadtxt("data.txt", dtype=int)
X, y = data[:, :-1], data[:, -1]

class Perceptron:
    def __init__(self, epoch=100):
        self.epoch = epoch

    def fit(self, X, y):
        self.w = np.zeros(X.shape[1], dtype=int)
        self.b = 0

        y = np.where(y == 1, -1, 1)

        for _ in range(self.epoch):
            tt = 0
            for xi, t in zip(X, y):
                z = xi @ self.w + self.b
                pred = 1 if z >= 0 else -1
                if pred != t:
                    tt = 0
                    if t == 1:
                        self.w += xi
                        self.b += 1
                    else:
                        self.w -= xi
                        self.b -= 1
                else:
                    tt += 1
            if tt == len(X):
                print(f"To'g'ri vazn {_}-siklda topildi")
                break

    def predict(self, x):
        z = x @ self.w + self.b
        return 2 if z >= 0 else 1

model = Perceptron()
model.fit(X, y)

test = np.array([1,0,0,0,0,0,1,0])
print(model.predict(test))
print(model.w)