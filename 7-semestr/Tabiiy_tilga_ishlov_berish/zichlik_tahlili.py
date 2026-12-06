import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_distances

df = pd.read_csv("text_vectors.csv")
ids = df["id"].values
topics = df["topic"].values
vektorlar = df.iloc[:, 2:].values

ID_QOSHISH = False
OZINI_HISOBGA_OLISH = True

belgilar = np.array(
    [f"{t}_{i:02d}" if ID_QOSHISH else str(t) for t, i in zip(topics, ids)]
)

dist = cosine_distances(vektorlar)
if not OZINI_HISOBGA_OLISH:
    np.fill_diagonal(dist, np.inf)

K_LAR = range(2, 6)

zichliklar = {}
for K in K_LAR:
    zichlik = []
    for i in range(len(vektorlar)):
        nn = np.argsort(dist[i])[:K]
        rho = K / (np.sum(dist[i][nn]) + 1e-10)
        zichlik.append(round(rho, 4))
    zichliklar[f"K={K}"] = np.array(zichlik)
zichliklar["ortacha"] = np.mean([zichliklar[f"K={K}"] for K in K_LAR], axis=0).round(4)

natija = {"tartib": np.arange(1, len(vektorlar) + 1)}
for nom, qiymatlar in zichliklar.items():
    tartib = np.argsort(-qiymatlar, kind="stable")
    natija[f"topic_{nom}"] = belgilar[tartib]
    natija[f"zichlik_{nom}"] = qiymatlar[tartib]
dist_df = pd.DataFrame(dist)
dist_df.index = ids
dist_df.columns = ids
print("\n" + "="*40)
print("📏 MASOFALAR MATRITSASI (Cosine Distance)")
print("="*40)
print(dist_df.round(3).to_string())
dist_df.round(4).to_csv("masofalar_matritsasi.csv")
print("\n✅ Matritsa 'masofalar_matritsasi.csv' fayliga saqlandi!")