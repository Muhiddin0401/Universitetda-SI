import numpy as np

def oqish(fayl):
    nomlar = open(fayl, encoding="utf-8-sig").readline().split(",")
    X = np.loadtxt(fayl, delimiter=",", skiprows=1, encoding="utf-8-sig")
    return [n.strip() for n in nomlar], X

def karrali_korrelyatsiya(X, mu, beta):
    C = np.corrcoef(X[:, [mu] + beta], rowvar=False)
    D = np.linalg.det(C)
    Db = np.linalg.det(C[1:, 1:])
    if abs(Db) < 1e-9:
        raise ValueError("β alomatlar o'zaro kollinear (biri boshqalaridan hosil bo'lgan)")
    R2 = 1 - D / Db
    return np.sqrt(np.clip(R2, 0, 1)), C[0, 1:]

def main():
    nomlar, X = oqish("3_1_data.csv")
    for i, nom in enumerate(nomlar, 1):
        print(i, nom)
    mu = int(input("\nAsosiy alomat (μ) raqami => ")) - 1
    s = input("β alomatlar raqamlari (probel bilan, hammasi uchun h) => ").strip().lower()
    beta = [i for i in range(len(nomlar)) if i != mu] if s == "h" else [int(x) - 1 for x in s.split()]
    R, r = karrali_korrelyatsiya(X, mu, beta)
    print(f"\nμ = {nomlar[mu]}")
    for b, rb in zip(beta, r):
        print(f"  r({nomlar[mu]}, {nomlar[b]}) = {rb:+.4f}")
    print(f"\nTo'plamli korrelyatsiya koeffitsiyenti R = {R:.4f}")
    print(f"Determinatsiya koeffitsiyenti R² = {R ** 2:.4f}")

main()
