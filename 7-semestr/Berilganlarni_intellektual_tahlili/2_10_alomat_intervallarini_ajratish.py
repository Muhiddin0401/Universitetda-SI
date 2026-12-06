import numpy as np


def oqish(fayl):
    nomlar = open(fayl, encoding="utf-8-sig").readline().strip().split(",")
    M = np.loadtxt(fayl, delimiter=",", skiprows=1, encoding="utf-8-sig")
    return [n.strip() for n in nomlar[:-1]], M[:, :-1], M[:, -1].astype(int)


def bol(lo, hi, q, p1, p2, n1, n2, natija):
    if lo > hi:
        return

    eng = None
    for u in range(lo, hi + 1):
        for v in range(u, hi + 1):
            a, b = p1[v + 1] - p1[u], p2[v + 1] - p2[u]     # d1(u,v), d2(u,v)
            farq = a / n1 - b / n2
            if eng is None or abs(farq) > eng[0] + 1e-12:
                eng = (abs(farq), u, v, a, b, 0 if abs(farq) < 1e-12 else (1 if farq > 0 else 2))

    mezon, u, v, a, b, ustun = eng
    bol(lo, u - 1, q, p1, p2, n1, n2, natija)
    natija.append((mezon, q[u], q[v], a, b, ustun))
    bol(v + 1, hi, q, p1, p2, n1, n2, natija)


def intervallar(r, sinf):
    q = np.unique(r)
    d1 = np.array([((r == x) & (sinf == 1)).sum() for x in q])
    d2 = np.array([((r == x) & (sinf == 2)).sum() for x in q])
    p1 = np.concatenate([[0], d1.cumsum()])
    p2 = np.concatenate([[0], d2.cumsum()])
    natija = []
    bol(0, len(q) - 1, q, p1, p2, p1[-1], p2[-1], natija)
    return natija


def main():
    fayl = input("Fayl nomi (Enter = 2_10_setosa_versicolor_data.csv) => ").strip() or "2_10_setosa_versicolor_data.csv"
    nomlar, X, sinf = oqish(fayl)
    n1, n2 = (sinf == 1).sum(), (sinf == 2).sum()
    print(f"{len(sinf)} ta obyekt: |K1| = {n1}, |K2| = {n2}")

    for j, nom in enumerate(nomlar):
        print(f"\n{nom}")
        for mezon, u, v, a, b, ustun in intervallar(X[:, j], sinf):
            nomi = f"K{ustun} ustun" if ustun else "ustunlik yo'q"
            print(f"   [{u:g}; {v:g}]  mezon = {mezon:.3f}  {nomi:<14} (K1: {a}/{n1}, K2: {b}/{n2})")


main()