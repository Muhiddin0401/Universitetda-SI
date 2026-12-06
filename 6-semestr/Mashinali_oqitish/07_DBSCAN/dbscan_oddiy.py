import numpy as np
import matplotlib.pyplot as plt

class SimpleDBSCAN:
    def __init__(self, eps=1.5, min_pts=3):
        self.eps = eps
        self.min_pts = min_pts

    def masofa(self, a, b):
        return np.sqrt(np.sum((a - b) ** 2))

    def qoshnilarni_top(self, X, idx):
        qoshnilar = []
        for i in range(len(X)):
            if self.masofa(X[idx], X[i]) <= self.eps:
                qoshnilar.append(i)
        return qoshnilar

    def fit(self, X):
        n = len(X)
        self.labels = np.full(n, -1)
        visited = np.full(n, False)
        cluster_id = 0

        for i in range(n):
            if visited[i]:
                continue

            visited[i] = True
            qoshnilar = self.qoshnilarni_top(X, i)

            if len(qoshnilar) < self.min_pts:
                self.labels[i] = -1
            else:
                self.labels[i] = cluster_id
                navbat = list(qoshnilar)

                while navbat:
                    j = navbat.pop(0)

                    if not visited[j]:
                        visited[j] = True
                        yangi = self.qoshnilarni_top(X, j)

                        if len(yangi) >= self.min_pts:
                            for q in yangi:
                                if q not in navbat:
                                    navbat.append(q)

                    if self.labels[j] == -1:
                        self.labels[j] = cluster_id



                cluster_id += 1

        return self


X = np.loadtxt("data.txt")

# model
model = SimpleDBSCAN(eps=1.5, min_pts=3)
model.fit(X)

print("Label lar:", model.labels)

for label in np.unique(model.labels):
    nuqtalar = X[model.labels == label]

    if label == -1:
        plt.scatter(nuqtalar[:, 0], nuqtalar[:, 1], c="black", marker="x", s=100, label="Noise")
    else:
        plt.scatter(nuqtalar[:, 0], nuqtalar[:, 1], label=f"Cluster {label}")

plt.title("DBSCAN")
plt.grid(True)
plt.legend()
plt.show()