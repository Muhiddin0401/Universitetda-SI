from time import sleep

import pandas as pd
from matplotlib import pyplot as plt


def chizish(guruhlar, markazlar, sarlavha="Kmeans"):
    ranglar = plt.cm.tab10.colors  # 10 ta tayyor rang

    for j in range(len(guruhlar)):
        rang = ranglar[j % len(ranglar)]

        if guruhlar[j]:  # bo'sh guruhni o'tkazib yuboramiz
            x, y = zip(*guruhlar[j])
            plt.scatter(x, y, color=rang, label=f"Klaster {j + 1}")

        plt.scatter(markazlar[j][0], markazlar[j][1],
                    color=rang, marker="*", s=300,
                    edgecolor="black", linewidth=1.2)

    plt.title(sarlavha)
    plt.xlabel("1-alomat")
    plt.ylabel("2-alomat")
    plt.legend()
    plt.grid(True)
    plt.show()


def euklid_distance(x, y):
    return sum((x[i] - y[i]) ** 2 for i in range(len(x))) ** 0.5


def chebishev_distance(x, y):
    return max(abs(x[i] - y[i]) for i in range(len(x)))


def yangi_markaz(guruh, eski_markaz):
    if not guruh:
        return list(eski_markaz)
    return [sum(p[i] for p in guruh) / len(guruh) for i in range(len(guruh[0]))]


def yaqinmi(a, b, eps=1e-6):
    return all(abs(a[i] - b[i]) < eps for i in range(len(a)))


def markazlar_teng(eski, yangi, eps=1e-6):
    return all(yaqinmi(eski[i], yangi[i], eps) for i in range(len(eski)))


def kmeans(A, k, masofa, boshlang, max_iter=100):
    markazlar = [list(p) for p in boshlang]

    for _ in range(max_iter):
        guruhlar = [[] for _ in range(k)]  # indekslar saqlanadi

        for i, p in enumerate(A):
            eng_yaqin = 0
            for j in range(1, k):
                if masofa(p, markazlar[j]) < masofa(p, markazlar[eng_yaqin]):
                    eng_yaqin = j
            guruhlar[eng_yaqin].append(i)  # p emas, i

        yangi_markazlar = [
            yangi_markaz([A[i] for i in guruhlar[j]], markazlar[j])
            for j in range(k)
        ]

        if markazlar_teng(markazlar, yangi_markazlar):
            break
        markazlar = yangi_markazlar

    return guruhlar, markazlar


def guruhlarni_chiqar(A, guruhlar, markazlar, alomatlar):
    for j, idx in enumerate(guruhlar):
        print(f"\n{j + 1}-guruh ({len(idx)} ta obyekt):")
        print("   №  " + "  ".join(f"{a[:12]:>12}" for a in alomatlar))
        for i in idx:
            print(f"   {i + 1:<3}" + "  ".join(f"{x:>12.1f}" for x in A[i]))
        sleep(1)


def malumot_oqish(fayl_nomi):
    with open(fayl_nomi, encoding="utf-8") as f:
        return [tuple(float(x) for x in qator.split(","))
                for qator in f if qator.strip()]


import random


def normallash(A):
    m, n = len(A), len(A[0])
    ort = [sum(p[i] for p in A) / m for i in range(n)]
    sig = [(sum((p[i] - ort[i]) ** 2 for p in A) / m) ** 0.5 for i in range(n)]
    return [tuple((p[i] - ort[i]) / sig[i] for i in range(n)) for p in A]


def main():
    ALOMATLAR = ["yosh", "oylik daromad (mln so'm)", "oylik xaridlar soni",
                 "o'rtacha chek (ming so'm)", "sodiqlik (yil)"]

    A = malumot_oqish("3_1_data.csv")      # asl ma'lumot (chiqarish uchun)
    Z = normallash(A)                      # normallashtirilgan (klasterlash uchun)

    k = 5
    if not (2 <= k < len(A)):
        raise ValueError("2 <= k < m bo'lishi kerak")

    boshlang = random.sample(Z, k)         # ikkala metrika uchun bir xil
    dist = int(input("Algoritmda foydalaniladigan distance:\n 1 - Evklid yoki 2 - Chebishev ===> "))
    if dist == 1:
        nom = "Evklid"
        f = euklid_distance
        guruhlar, markazlar = kmeans(Z, k, f, boshlang)
        print(f"\n===== {nom} =====")
        guruhlarni_chiqar(A, guruhlar, markazlar, ALOMATLAR)   # sikldan tashqarida, A asl
    else:
        nom = "Chebishev"
        f = chebishev_distance
        guruhlar, markazlar = kmeans(Z, k, f, boshlang)
        print(f"\n===== {nom} =====")
        guruhlarni_chiqar(A, guruhlar, markazlar, ALOMATLAR)   # sikldan tashqarida, A asl

        # grafik kerak bo'lsa (pca_chizish ni qo'shgan bo'lsangiz):
        # nuqta_guruhlar = [[Z[i] for i in idx] for idx in guruhlar]
        # pca_chizish(Z, nuqta_guruhlar, markazlar, f"K-means ({nom})")


main()
