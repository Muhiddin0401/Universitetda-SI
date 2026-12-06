import numpy as np


def short_mat(sikl, mat, tug):
    for sikll in range(sikl):
        m = len(mat)
        nat = np.zeros((m - 1, m - 1))
        for i in range(m - 1):
            for j in range(m - 1):
                nat[i][j] = (mat[i][j] * tug[0][0] + mat[i][j + 1] * tug[0][1] +
                             mat[i + 1][j] * tug[1][0] + mat[i + 1][j + 1] * tug[1][1])
        print(f"{sikll + 1}-qisqartirish:\n", nat)
        mat = nat
    return nat


mat = [[0, 0, 0, 0, 0, 0],
       [0, 1, 4, 4, 3, 0],
       [0, 3, 0, 0, 2, 0],
       [0, 1, 1, 3, 5, 0],
       [0, 0, 2, 4, 2, 0],
       [0, 0, 0, 0, 0, 0]]

tug = [[0, 2],
       [1, 1]]

sikl = 2

print("Nolli matritsa:\n", mat)
nat = short_mat(sikl, mat, tug)
