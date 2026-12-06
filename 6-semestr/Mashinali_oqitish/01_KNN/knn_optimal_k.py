import numpy as np


def masofa(x1, x2):
    mas = 0
    for i in range(len(x1)):
        mas += (x1[i] - x2[i]) ** 2
    return np.sqrt(mas)


def barcha_qushnilar(mat):
    n = len(mat)
    qoshnilar = np.zeros((n, n))

    for i in range(n):
        x1 = mat[i][:-1]
        for j in range(n):
            x2 = mat[j][:-1]
            qoshnilar[i][j] = masofa(x1, x2)

    return qoshnilar


def optimal_k_topish(mat):
    y = mat[:, -1]
    n = len(mat)

    masofa_mat = barcha_qushnilar(mat)

    k_max = n - 1
    eng_k = 1
    eng_kichik_xato = float("inf")

    for k in range(1, k_max + 1):

        bashoratlar = []

        for i in range(n):
            indekslar = np.argsort(masofa_mat[i])
            indekslar = indekslar[indekslar != i]

            eng_yaqin = indekslar[:k]
            y_qoshnilar = y[eng_yaqin]

            bashorat = np.mean(y_qoshnilar)
            bashoratlar.append(bashorat)

        bashoratlar = np.array(bashoratlar)

        # 🔥 SAE hisoblash
        xato = np.sum(np.abs(y - bashoratlar))

        print(f"k = {k}, SAE = {xato}")

        if xato < eng_kichik_xato:
            eng_kichik_xato = xato
            eng_k = k

    return eng_k, eng_kichik_xato

def yangi_obyekt_bashorat(mat, yangi_x, k):
    X = mat[:, :-1]
    y = mat[:, -1]

    masofalar = []

    for x_train in X:
        masofalar.append(masofa(x_train, yangi_x))

    masofalar = np.array(masofalar)

    indekslar = np.argsort(masofalar)[:k]
    y_qoshnilar = y[indekslar]

    return np.mean(y_qoshnilar)


mat = []
with open("KNN_data.txt", "r", encoding="utf-8") as f:
    for qator in f:
        qator = qator.strip()
        if qator:
            sonlar = list(map(float, qator.split()))
            mat.append(sonlar)
mat = np.array(mat)

# print("Y lar:", mat[:, -1])
print("Masofa matritsasi:\n", barcha_qushnilar(mat))
print()

optimal_k, eng_kichik_xato = optimal_k_topish(mat)

print("\nOptimal k:", optimal_k)
print("eng_kichik_xato", eng_kichik_xato)

yangi = np.array([4, 3, 1])

bashorat = yangi_obyekt_bashorat(mat, yangi, optimal_k)
print("\nYangi obyekt:", yangi)
print("Optimal k bo‘yicha bashorat:", round(bashorat, 4))
