import numpy as np

def short_mat(sikl, mat, tug_C, tug_D):
    m = len(mat)
    nat = np.zeros((m - 1, m - 1))
    tug = tug_C
    for sikll in range(sikl):
        for i in range(m - 1):
            for j in range(m - 1):
                nat[i][j] = (mat[i][j] * tug[0][0] + mat[i][j + 1] * tug[0][1] +
                             mat[i + 1][j] * tug[1][0] + mat[i + 1][j + 1] * tug[1][1])
        print(f"{sikll+1}-qisqartirish:\n", nat)
        mat = nat
        m = len(mat)
        nat = np.zeros((m-1, m-1))
        tug = tug_D
    return nat


mat = [[1, 4, 4, 3],
       [3, 0, 0, 2],
       [1, 1, 3, 5],
       [0, 2, 4, 2]]

tug_C = [[0, 2],
         [1, 1]]

tug_D = [[1, 0],
         [2, 2]]

sikl = 2

nat = short_mat(sikl, mat, tug_C, tug_D)