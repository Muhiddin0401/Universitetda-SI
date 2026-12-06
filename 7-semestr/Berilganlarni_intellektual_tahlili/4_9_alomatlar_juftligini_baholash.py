import numpy as np
from itertools import combinations


def oqish(fayl):
    qatorlar = [q for q in open(fayl, encoding="utf-8-sig").read().splitlines() if q.strip()]
    nomlar = [x.strip() for x in qatorlar[0].split(",")][:-1]
    nominal = [n.endswith("(nom)") for n in nomlar]
    M = np.array([[float(x) for x in q.split(",")] for q in qatorlar[1:]])
    return nomlar, nominal, M[:, :-1], M[:, -1].astype(int)


def masofalar(X, nominal, juftlik):
    D = np.zeros((len(X), len(X)))
    for c in juftlik:
        x = X[:, c]
        if nominal[c]:
            D += x[:, None] != x[None, :]
        else:
            if x.max() > x.min():
                x = (x - x.min()) / (x.max() - x.min())
            D += np.abs(x[:, None] - x[None, :])
    return D


def hissa(D, sinf, i):
    p = sinf[i]
    nP, nQ = (sinf == p).sum(), (sinf != p).sum()
    tartib = np.argsort(D[i], kind="stable")
    eng, dp, dq = 0.0, 0, 0
    for k, j in enumerate(tartib):
        if sinf[j] == p:
            dp += 1
        else:
            dq += 1
        if k + 1 < len(tartib) and abs(D[i, tartib[k + 1]] - D[i, j]) < 1e-9:
            continue
        a, b = dp / nP, dq / nQ
        eng = max(eng, a / (a + b) * a)
    return eng


def juftlik_bahosi(X, nominal, sinf, juftlik):
    D = masofalar(X, nominal, juftlik)
    return [hissa(D, sinf, i) for i in range(len(sinf))]


def main():
    fayl = input("Fayl nomi (Enter = 4_9_data.csv) => ").strip() or "4_9_data.csv"
    nomlar, nominal, X, sinf = oqish(fayl)
    if not np.isin(sinf, [1, 2]).all():
        raise ValueError("Sinf faqat 1 yoki 2 bo'lishi kerak")
    m = len(sinf)
    print(f"{m} ta obyekt, {len(nomlar)} ta alomat: |K1| = {(sinf == 1).sum()}, |K2| = {(sinf == 2).sum()}")
    print(f"R chegarasi: {m / 2:g} <= R <= {m}\n")

    natijalar = []
    for juftlik in combinations(range(len(nomlar)), 2):
        h = juftlik_bahosi(X, nominal, sinf, juftlik)
        natijalar.append((sum(h), juftlik, h))
    natijalar.sort(key=lambda t: -t[0])

    print(f"{'R':>8}   alomatlar juftligi")
    for R, (a, b), _ in natijalar:
        print(f"{R:>8.3f}   {nomlar[a]}  +  {nomlar[b]}")

    R, (a, b), h = natijalar[0]
    print(f"\nEng yaxshi juftlik: ({nomlar[a]}, {nomlar[b]}), R = {R:.3f}")
    print("\nObyektlarning hissalari (eng yaxshi juftlik):")
    print(f"{'№':<4}{'sinf':<6}{'hissa':>8}")
    for i in range(m):
        print(f"{i + 1:<4}K{sinf[i]:<5}{h[i]:>8.3f}")


main()