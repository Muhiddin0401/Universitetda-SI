# 10-misol
def sehrli_kvadratmi(mat):
    n = len(mat)

    asosiy_diag = sum(mat[i][i] for i in range(n))

    yon_diag = sum(mat[i][n - i - 1] for i in range(n))

    if asosiy_diag != yon_diag:
        return False

    for i in range(n):
        satr_yigindi = sum(mat[i])
        ustun_yigindi = sum(mat[j][i] for j in range(n))
        if satr_yigindi != asosiy_diag or ustun_yigindi != asosiy_diag:
            return False

    return True

matritsa = [
    [47, 58, 69, 80, 1, 12, 23, 34, 45],
    [57, 68, 79, 9, 11, 22, 33, 44, 46],
    [67, 78, 8, 10, 21, 32, 43, 54, 56],
    [77, 7, 18, 20, 31, 42, 53, 55, 66],
    [6, 17, 19, 30, 41, 52, 63, 65, 76],
    [16, 27, 29, 40, 51, 62, 64, 75, 5],
    [26, 28, 39, 50, 61, 72, 74, 4, 15],
    [36, 38, 49, 60, 71, 73, 3, 14, 25],
    [37, 48, 59, 70, 81, 2, 13, 24, 35]
]

if sehrli_kvadratmi(matritsa):
    print("Bu sehrli kvadrat!")
else:
    print("Bu sehrli kvadrat emas.")
