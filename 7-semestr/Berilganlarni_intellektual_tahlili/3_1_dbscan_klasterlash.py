import numpy as np
import matplotlib.pyplot as plt


def euklid(x, y):
    return sum((a - b) ** 2 for a, b in zip(x, y)) ** 0.5


def chebishev(x, y):
    return max(abs(a - b) for a, b in zip(x, y))


def oqish(fayl):
    qatorlar = [q for q in open(fayl, encoding="utf-8-sig").read().splitlines() if q.strip()]
    nomlar = [x.strip() for x in qatorlar[0].split(",") if x.strip()]
    A = [[float(x) for x in q.split(",") if x.strip()] for q in qatorlar[1:]]
    return nomlar, A


def normallash(A):
    ort = [sum(c) / len(c) for c in zip(*A)]
    sig = [(sum((v - o) ** 2 for v in c) / len(c)) ** 0.5 for c, o in zip(zip(*A), ort)]
    return [[(v - o) / s for v, o, s in zip(p, ort, sig)] for p in A]


def dbscan(A, eps, min_pts, f):
    n = len(A)
    belgi = [None] * n                 # None - ko'rilmagan, -1 - shovqin, 0,1,2.. - klaster
    qoshni = lambda i: [j for j in range(n) if f(A[i], A[j]) <= eps]
    klaster = 0

    for i in range(n):
        if belgi[i] is not None:
            continue
        q = qoshni(i)
        if len(q) < min_pts:           # zich emas -> shovqin
            belgi[i] = -1
            continue
        belgi[i] = klaster             # yangi klaster
        while q:
            j = q.pop()
            if belgi[j] == -1:         # shovqin edi, chegara nuqta bo'ldi
                belgi[j] = klaster
            if belgi[j] is not None:
                continue
            belgi[j] = klaster
            qj = qoshni(j)
            if len(qj) >= min_pts:     # zich nuqta -> klaster kengayadi
                q += qj
        klaster += 1
    return belgi


def k_masofalar(A, min_pts, f):
    """Har bir nuqtadan min_pts-nuqtagacha masofa (kichikdan kattaga)."""
    return sorted(sorted(f(p, q) for q in A)[min_pts - 1] for p in A)


def chizish(Z, belgi, sarlavha):
    """Ko'p alomatni PCA bilan 2 o'lchamga tushirib chizadi (belgi -1 = shovqin)."""
    Z = np.array(Z) - np.mean(Z, axis=0)
    P = Z @ np.linalg.svd(Z, full_matrices=False)[2][:2].T
    b = np.array(belgi)
    plt.scatter(P[b >= 0, 0], P[b >= 0, 1], c=b[b >= 0], cmap="tab10", s=60)
    plt.scatter(P[b < 0, 0], P[b < 0, 1], c="black", marker="x", s=60)
    plt.title(sarlavha)
    plt.grid(True)
    plt.show()


def main():
    nomlar, A = oqish("3_1_data.csv")
    Z = normallash(A)

    f = euklid if input("Masofa: 1 - Evklid, 2 - Chebishev => ") == "1" else chebishev
    min_pts = int(input("min_pts (masalan 5) => "))

    print(f"Har bir nuqtadan {min_pts}-nuqtagacha masofalar (kichikdan kattaga):")
    print([round(x, 2) for x in k_masofalar(Z, min_pts, f)])

    eps = float(input("eps (yuqoridagi ro'yxatdagi sakrashga qarab tanlang) => "))

    belgi = dbscan(Z, eps, min_pts, f)

    for c in sorted(set(belgi)):
        idx = [i for i in range(len(A)) if belgi[i] == c]
        print(f"\n{'Shovqin' if c == -1 else f'{c + 1}-guruh'} ({len(idx)} ta obyekt):")
        for i in idx:
            print(i + 1, A[i])

    chizish(Z, belgi, f"DBSCAN (eps={eps}, min_pts={min_pts})")


main()