import os
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

import re
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

BASE = os.path.dirname(os.path.abspath(__file__))
PAPKA = os.path.join(BASE, "data")   # matnlar shu papkada: talim_01.txt, (y)siyosat_16.txt, ...
BO_LAK_SOZ = 50                      # bitta bo'lakdagi taxminiy so'zlar soni (model 128 tokengacha ko'radi)

# Fayl nomi: <mavzu>_<id>.txt  ->  mavzu = "_" dan oldingi qism, id = oxiridagi raqam
andoza = re.compile(r"^(.+)_(\d+)\.txt$", re.IGNORECASE)

yozuvlar = []
for fn in os.listdir(PAPKA):
    m = andoza.match(fn)
    if not m:
        if fn.lower().endswith(".txt"):
            print("Nomi mos kelmadi, o'tkazib yuborildi:", fn)
        continue
    with open(os.path.join(PAPKA, fn), encoding="utf-8") as f:
        matn = f.read().strip()
    if not matn:
        print("Bo'sh fayl, o'tkazib yuborildi:", fn)
        continue
    yozuvlar.append((int(m.group(2)), m.group(1), matn))

yozuvlar.sort(key=lambda x: x[0])   # id bo'yicha tartiblash
ids = [y[0] for y in yozuvlar]
topics = [y[1] for y in yozuvlar]
texts = [y[2] for y in yozuvlar]

if len(ids) != len(set(ids)):
    raise SystemExit("Takroriy id bor: ikki faylning oxiridagi raqami bir xil")
print("data/ papkasida:", len(texts), "ta matn o'qildi")


def bolaklash(matn, n=BO_LAK_SOZ):
    """Matnni gaplarga ajratib, ~n so'zlik bo'laklarga yig'adi."""
    gaplar = re.split(r"(?<=[.!?])\s+", matn)
    bolaklar, joriy, soni = [], [], 0
    for g in gaplar:
        s = len(g.split())
        if joriy and soni + s > n:
            bolaklar.append(" ".join(joriy))
            joriy, soni = [], 0
        joriy.append(g)
        soni += s
    if joriy:
        bolaklar.append(" ".join(joriy))
    return bolaklar


model = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
model.max_seq_length = 128


embeddings = np.array([
    model.encode(bolaklash(t), show_progress_bar=False).mean(axis=0) for t in texts
])

df = pd.DataFrame(embeddings)
df.insert(0, "id", ids)
df.insert(1, "topic", topics)
df.to_csv(os.path.join(BASE, "text_vectors.csv"), index=False)

print("Saqlandi:", df.shape)
print(df[["id", "topic"]].to_string(index=False))