import numpy as np

def oqish(fayl):
    nomlar = open(fayl, encoding="utf-8-sig").readline().strip().split(",")
    M = np.loadtxt(fayl, delimiter=",", skiprows=1, encoding="utf-8-sig").astype(int)
    return [n.strip() for n in nomlar[:-1]], M

fayl = "2_27_data.csv"
nomlar, X = oqish(fayl)
H = X[np.argsort(X[:, -1], kind="stable")]
print(nomlar)


bir_xillik = [0,0,0,0,0]
for o in H:
    for i in range(5):
        if o[i] == o[-1]:
            bir_xillik[i] += 1
print(bir_xillik, "\n")
print(H)