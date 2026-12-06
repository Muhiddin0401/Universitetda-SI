import numpy as np


def matritsani_datasetga(mat):
    X = []
    y = []

    qator, ustun = mat.shape

    for i in range(qator):
        for j in range(ustun):
            X.append([i, j])
            y.append(mat[i, j])

    return np.array(X), np.array(y)


class KNN:
    def __init__(self, k):
        self.k = k
    def moslash(self, X, y):
        self.X_train = X
        self.y_train = y

    def masofa(self, a, b):
        return np.sqrt(np.sum((a - b) ** 2))

    def bashorat_bitta(self, nuqta):
        masofalar = []

        for x_train in self.X_train:
            masofalar.append(self.masofa(nuqta, x_train))

        masofalar = np.array(masofalar)

        indekslar = np.argsort(masofalar)[:self.k]
        k_qiymatlar = self.y_train[indekslar]

        return np.mean(k_qiymatlar)

    def bashorat(self, X_test):
        natija = []

        for nuqta in X_test:
            natija.append(self.bashorat_bitta(nuqta))

        return np.array(natija)


def foldlarga_bol(n, fold=5):
    indekslar = np.arange(n)
    np.random.shuffle(indekslar)
    return np.array_split(indekslar, fold)


def train_val_idx(foldlar, i):
    val_idx = foldlar[i]

    train_idx = []
    for j in range(len(foldlar)):
        if j != i:
            train_idx.extend(foldlar[j])

    return np.array(train_idx), val_idx


def k_xatosi(X, y, k, foldlar):
    umumiy_xato = 0

    for i in range(len(foldlar)):
        train_idx, val_idx = train_val_idx(foldlar, i)

        model = KNN(k)
        model.moslash(X[train_idx], y[train_idx])

        bashorat = model.bashorat(X[val_idx])

        xato = np.mean((y[val_idx] - bashorat) ** 2)
        umumiy_xato += xato

    return umumiy_xato / len(foldlar)


def optimal_k(X, y, fold=3):
    n = len(X)
    foldlar = foldlarga_bol(n, fold)

    k_max = int(np.sqrt(n))

    eng_kichik_xato = float("inf")
    eng_yaxshi_k = 1

    for k in range(1, k_max + 1):
        xato = k_xatosi(X, y, k, foldlar)

        if xato < eng_kichik_xato:
            eng_kichik_xato = xato
            eng_yaxshi_k = k

    return eng_yaxshi_k


if __name__ == "__main__":

    mat = []
    with open("KNN_data.txt", "r", encoding="utf-8") as f:
        for qator in f:
            qator = qator.strip()
            if qator:
                sonlar = list(map(float, qator.split()))
                mat.append(sonlar)
    mat = np.array(mat)

    X, y = matritsani_datasetga(mat)

    opt_k = optimal_k(X, y)
    print("Optimal k:", opt_k)

    model = KNN(opt_k)
    model.moslash(X, y)

    yangi = np.array([[3, 3]])
    bashorat = model.bashorat(yangi)

    print("Koordinata:", yangi[0])
    print("Bashorat qilingan qiymat:", round(bashorat[0], 3))