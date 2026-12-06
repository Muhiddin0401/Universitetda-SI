import numpy as np
import matplotlib.pyplot as plt
from scipy.spatial.distance import cdist


def oqish(fayl):
    nomlar = open(fayl, encoding="utf-8-sig").readline().split(",")
    X = np.loadtxt(fayl, delimiter=",", skiprows=1, encoding="utf-8-sig")
    return [n.strip() for n in nomlar], X


def boshlangich(D, k):
    """Zich nuqtalardan boshlang'ich medoid tanlash (D - masofalar matritsasi)."""
    m = max(2, len(D) // k)
    zich = np.sort(D, axis=1)[:, 1:m + 1].mean(axis=1) + 1e-9
    tanlangan = [int(zich.argmin())]
    while len(tanlangan) < k:
        ball = D[:, tanlangan].min(axis=1) / zich
        ball[tanlangan] = -1
        tanlangan.append(int(ball.argmax()))
    return tanlangan


def kmedoids(D, k, medoidlar, max_iter=100, tarix=None):
    """tarix - bo'sh ro'yxat berilsa, har bir epochdagi (belgi, medoidlar) shu yerga yoziladi."""
    for _ in range(max_iter):
        belgi = D[:, medoidlar].argmin(axis=1)
        if tarix is not None:
            tarix.append((belgi.copy(), list(medoidlar)))
        yangi = []
        for j in range(k):
            g = np.where(belgi == j)[0]
            if len(g) == 0:
                yangi.append(medoidlar[j])
            else:
                yangi.append(int(g[D[np.ix_(g, g)].sum(axis=1).argmin()]))
        if yangi == medoidlar:
            break
        medoidlar = yangi
    return belgi, medoidlar


def epochlarni_chiqar(D, tarix):
    for e, (belgi, medoidlar) in enumerate(tarix, 1):
        xarajat = D[:, medoidlar].min(axis=1).sum()
        print(f"\n===== {e}-epoch  (xarajat = {xarajat:.2f}) =====")
        for j, m in enumerate(medoidlar):
            idx = (np.where(belgi == j)[0] + 1).tolist()
            print(f"  {j + 1}-guruh, medoid {m + 1}-obyekt: {idx}")
    print("\nOxirgi epochda medoidlar o'zgarmadi -> algoritm to'xtadi")


def epochlarni_chizish(Z, tarix, sarlavha):
    Zm = Z - Z.mean(axis=0)
    P = Zm @ np.linalg.svd(Zm, full_matrices=False)[2][:2].T
    ustun = min(3, len(tarix))
    qator = -(-len(tarix) // ustun)
    fig, oqlar = plt.subplots(qator, ustun, figsize=(5 * ustun, 4 * qator), squeeze=False)
    for ax in oqlar.ravel():
        ax.axis("off")
    for e, (belgi, medoidlar) in enumerate(tarix):
        ax = oqlar[e // ustun][e % ustun]
        ax.axis("on")
        ax.scatter(P[:, 0], P[:, 1], c=belgi, cmap="tab10", s=50)
        ax.scatter(P[medoidlar, 0], P[medoidlar, 1], marker="*", s=300, c="red", edgecolor="black")
        for m in medoidlar:
            ax.annotate(str(m + 1), P[m], xytext=(6, 6), textcoords="offset points", fontweight="bold")
        ax.set_title(f"{e + 1}-epoch")
        ax.grid(True)
    fig.suptitle(sarlavha)
    plt.tight_layout()
    plt.show()


def main():
    nomlar, X = oqish("3_1_data.csv")
    Z = (X - X.mean(axis=0)) / X.std(axis=0)

    k = int(input("Nechta guruh (k) => "))
    metrika = "euclidean" if input("Masofa: 1 - Evklid, 2 - Chebishev => ") == "1" else "chebyshev"
    zichlik = input("Boshlang'ich medoidlar: 1 - zichlik bo'yicha, 2 - tasodifiy => ") == "1"

    D = cdist(Z, Z, metric=metrika)
    boshlang = boshlangich(D, k) if zichlik else [int(i) for i in np.random.choice(len(Z), k, replace=False)]

    tarix = []
    belgi, medoidlar = kmedoids(D, k, boshlang, tarix=tarix)

    epochlarni_chiqar(D, tarix)

    print("\n===== YAKUNIY NATIJA =====")
    for j in range(k):
        idx = np.where(belgi == j)[0]
        print(f"\n{j + 1}-guruh ({len(idx)} ta obyekt), medoid: {medoidlar[j] + 1}-obyekt {X[medoidlar[j]]}")
        for i in idx:
            print(i + 1, X[i])

    epochlarni_chizish(Z, tarix, f"k-medoids epochlari (k={k}, {metrika})")


if __name__ == "__main__":
    main()