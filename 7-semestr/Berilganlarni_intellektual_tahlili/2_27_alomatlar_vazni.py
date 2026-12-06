import numpy as np


def oqish(fayl):
    nomlar = open(fayl, encoding="utf-8-sig").readline().strip().split(",")
    M = np.loadtxt(fayl, delimiter=",", skiprows=1, encoding="utf-8-sig").astype(int)
    return [n.strip() for n in nomlar[:-1]], M[:, :-1], M[:, -1]


def alomat_vazni(x, sinf):
    n1, n2 = (sinf == 1).sum(), (sinf == 2).sum()
    g1 = {j: ((x == j) & (sinf == 1)).sum() for j in (1, 2)}
    g2 = {j: ((x == j) & (sinf == 2)).sum() for j in (1, 2)}

    lam = 1 - (g1[1] * g2[1] + g1[2] * g2[2]) / (n1 * n2)
    beta = sum(g * (g - 1) for g in (g1[1], g1[2], g2[1], g2[2])) \
           / (n1 * (n1 - 1) + n2 * (n2 - 1))
    v = lam * beta
    mu = {j: v * (g1[j] / n1 - g2[j] / n2) for j in (1, 2)}
    return g1, g2, lam, beta, v, mu


def main():
    fayl = "2_27_data.csv"
    nomlar, X, sinf = oqish(fayl)
    if not np.isin(X, [1, 2]).all() or not np.isin(sinf, [1, 2]).all():
        raise ValueError("Alomat qiymatlari va sinf faqat 1 yoki 2 bo'lishi kerak")
    n1, n2 = (sinf == 1).sum(), (sinf == 2).sum()
    print(f"{len(sinf)} ta obyekt: |K1| = {n1}, |K2| = {n2}\n")

    natijalar = [alomat_vazni(X[:, c], sinf) for c in range(X.shape[1])]
    print(f"{'alomat':<28}{'K1 (1/2)':>10}{'K2 (1/2)':>10}{'lam':>8}{'beta':>8}{'v':>8}{'mu(1)':>9}{'mu(2)':>9}")
    for nom, (g1, g2, lam, beta, v, mu) in zip(nomlar, natijalar):
        print(f"{nom[:27]:<28}{f'{g1[1]}/{g1[2]}':>10}{f'{g2[1]}/{g2[2]}':>10}"
              f"{lam:>8.3f}{beta:>8.3f}{v:>8.3f}{mu[1]:>+9.3f}{mu[2]:>+9.3f}")

    Z = []
    for i in range(len(sinf)):
        z = 0
        for c in range(X.shape[1]):
            mu = natijalar[c][5]
            z += mu[X[i, c]]
        Z.append(z)
    Z = np.array(Z)

    print(f"\n{'№':<4}{'sinf':<6}{'Z':>8}   natija")
    for i in range(len(sinf)):
        z = Z[i]
        taxmin = "K1" if z > 0 else "K2" if z < 0 else "aniqlanmadi"
        xato = (sinf[i] == 1 and z < 0) or (sinf[i] == 2 and z > 0)
        print(f"{i + 1:<4}K{sinf[i]:<5}{z:>+8.3f}   {taxmin:<12}{'<- xato' if xato else ''}")

    p1 = ((sinf == 1) & (Z < 0)).sum()
    p2 = ((sinf == 2) & (Z > 0)).sum()
    print(f"\np1 = {p1}  (K1 obyekti, lekin Z < 0)")
    print(f"p2 = {p2}  (K2 obyekti, lekin Z > 0)")


main()