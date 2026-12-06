import re
import numpy as np
import pandas as pd

FAYL = "2_7_20_jumlalar.txt"
T = 0.10


def tokenlash(jumla):
    jumla = jumla.lower()
    for belgi in ("’", "ʻ", "ʼ", "`", "‘"):
        jumla = jumla.replace(belgi, "'")
    sozlar = re.findall(r"[\w']+", jumla)
    return [s.strip("'") for s in sozlar if s.strip("'")]


with open(FAYL, encoding="utf-8") as f:
    jumlalar = [qator.strip() for qator in f if qator.strip()]
sozlar = [tokenlash(j) for j in jumlalar]
n = len(jumlalar)

lugat = sorted(set(w for s in sozlar for w in s))
print(lugat)
C = np.zeros((n, len(lugat)))
for i, s in enumerate(sozlar):
    for w in s:
        C[i, lugat.index(w)] += 1
print(C)

TF = C / C.sum(axis=1, keepdims=True)

df = (C > 0).sum(axis=0)
IDF = np.log(n / df)

W = TF * IDF

surat = W @ W.T
uzunlik = np.sqrt((W ** 2).sum(axis=1))
maxraj = np.outer(uzunlik, uzunlik)
SIM = np.divide(surat, maxraj, out=np.zeros_like(surat), where=maxraj > 0)

SIM[(SIM < T) & ~np.eye(n, dtype=bool)] = 0.0

nomlar = [f"J{i + 1}" for i in range(n)]
print(f"{n} ta jumla, {len(lugat)} ta so'z, chegara T = {T}")
print(f"Matritsa o'lchamlari: C, TF, W = {C.shape}, IDF = {IDF.shape}, SIM = {SIM.shape}\n")

print("O'xshashlik matritsasi:")
print(pd.DataFrame(SIM, index=nomlar, columns=nomlar).round(2).to_string())

B = SIM.copy()
np.fill_diagonal(B, -1)
i, j = np.unravel_index(np.argmax(B), B.shape)
print(f"\nEng o'xshash juftlik: J{i + 1} va J{j + 1}, sim = {SIM[i, j]:.4f}")
print(f"J{i + 1}:", jumlalar[i])
print(f"J{j + 1}:", jumlalar[j])

pd.DataFrame(W, index=nomlar, columns=lugat).round(4).to_csv("tfidf_matritsa.csv", encoding="utf-8")
pd.DataFrame(SIM, index=nomlar, columns=nomlar).round(4).to_csv("oxshashlik_matritsa.csv", encoding="utf-8")
print("\nSaqlandi: tfidf_matritsa.csv, oxshashlik_matritsa.csv")

for i in range(len(jumlalar)):
    print(f"J{i+1} - {jumlalar[i]}")
print("\nGrafdagi qirralar (o'xshashligi T dan yuqori):")
qirralar = [(i, j, SIM[i][j]) for i in range(n) for j in range(i + 1, n) if SIM[i][j] > 0]
for i, j, q in sorted(qirralar, key=lambda x: -x[2]):
    print(f"  J{i + 1} - J{j + 1}: {q:.4f}")
if not qirralar:
    print("  (qirra yo'q: T ni kamaytirib ko'ring)")

