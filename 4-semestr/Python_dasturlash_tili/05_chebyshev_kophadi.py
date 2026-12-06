def chebyshev_coeffs(k):
    if k == 0:
        return [1]
    elif k == 1:
        return [1]
    else:
        T_1 = chebyshev_coeffs(k - 1)
        T_2 = chebyshev_coeffs(k - 2)

        T_k = [0] * (len(T_1) + 1)
        for i in range(len(T_1)):
            T_k[i + 1] += 2 * T_1[i]

        for i in range(len(T_2)):
            T_k[i] -= T_2[i]

        return T_k

k = int(input("Chebyshev ko'phadining darajasini kiriting: "))
coeffs = chebyshev_coeffs(k)
print(f"T_{k}(x) koeffitsiyentlari: {coeffs}")