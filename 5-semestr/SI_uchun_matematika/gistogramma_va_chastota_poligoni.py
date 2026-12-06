import random

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


def plot_hist_and_freqpoly(data, bins=10):
    """
    Histogramma va chastotalar poligonini chizuvchi funksya.

    Parametrlar:
        data (list yoki array): raqamli ma'lumotlar
        bins (int): binlar soni
    """
    data = np.array(data)

    # Histogramma uchun hisob-kitob
    counts, bin_edges = np.histogram(data, bins=bins)
    bin_centers = (bin_edges[:-1] + bin_edges[1:]) / 2

    # Chastotalar poligoni uchun nuqtalar
    poly_x = np.concatenate(([bin_edges[0]], bin_centers, [bin_edges[-1]]))
    poly_y = np.concatenate(([0], counts, [0]))

    # 📌 Histogramma
    plt.figure(figsize=(8, 5))
    plt.hist(data, bins=bin_edges)
    plt.title("Histogramma")
    plt.xlabel("Qiymatlar")
    plt.ylabel("Chastota (Count)")
    plt.grid(True, linestyle=':')
    plt.show()

    # 📌 Chastotalar poligoni
    plt.figure(figsize=(8, 5))
    plt.plot(poly_x, poly_y, marker='o')
    plt.title("Chastotalar poligoni")
    plt.xlabel("Qiymatlar")
    plt.ylabel("Chastota (Count)")
    plt.grid(True, linestyle=':')
    plt.show()

    # 📌 Chastotalar jadvali
    freq_table = pd.DataFrame({
        "bin_left": bin_edges[:-1],
        "bin_right": bin_edges[1:],
        "bin_center": bin_centers,
        "count": counts
    })

    print(freq_table)


# -----------------------
# Namuna ma'lumotlar
matrit = []
n = 20
for i in range(n):
    matrit.append(random.randint(1, 10))
print(matrit)

# Chizish
plot_hist_and_freqpoly(matrit, bins=7)
