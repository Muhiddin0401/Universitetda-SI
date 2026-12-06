import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

# Matritsani transponiranglash
# A = np.array([[1, 2, 3],
#               [4, 5, 6],
#               [7, 8, 9]])
#
# A_T = A.T
#
# print("Asl matritsa:")
# print(A)
# print("\nTransponlangan matritsa:")
# print(A_T)


# Determinant topish
# B = np.array([[2, 3],
#               [1, 4]])
#
# det_B = np.linalg.det(B)
#
# print("Matritsa:")
# print(B)
# print(f"\nDeterminant: {det_B:.2f}")  # 2*4 - 3*1 = 8 - 3 = 5


# Rank hisoblash
# C = np.array([[1, 2, 3],
#               [2, 4, 6],
#               [3, 6, 9]])
#
# rank_C = np.linalg.matrix_rank(C)
#
# print("Matritsa:")
# print(C)
# print(f"\nRank: {rank_C}")


# Eignvalues topish
# D = np.array([[4, 2],
#               [1, 3]])
#
# eigenvalues, eigenvectors = np.linalg.eig(D)
#
# print("Matritsa:")
# print(D)
# print(f"\nEigenvalues: {eigenvalues}")
# print("\nEigenvectors:")
# print(eigenvectors)


# # PCA misol yaratish
# np.random.seed(0)
# X = np.random.randn(100, 2)
# # Bir oz korrelyatsiya qo'shamiz
# X[:, 1] = X[:, 0] * 0.5 + X[:, 1] * 0.5
#
# # PCA qilamiz
# pca = PCA(n_components=1)  # 2D → 1D
# X_pca = pca.fit_transform(X)
#
# print("Asl ma'lumot o'lchami:", X.shape)      # (100, 2)
# print("PCA dan keyin o'lcham:", X_pca.shape)  # (100, 1)
# print(f"1-o'q ma'lumotning {pca.explained_variance_ratio_[0]*100:.1f}% ni tushuntiradi")
#
# # Grafik chizish (ixtiyoriy)
# plt.scatter(X[:, 0], X[:, 1], alpha=0.6, label='Asl ma\'lumot')
# plt.scatter(X_pca, np.zeros_like(X_pca), color='red', label='PCA (1D)')
# plt.legend()
# plt.title("PCA: 2D → 1D")
# plt.show()