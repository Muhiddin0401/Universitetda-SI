from pathlib import Path
from collections import Counter

fayl = Path("BioTxt")
fayl_count = sum(1 for f in fayl.iterdir() if f.is_file())

matnlar = ""
for i in range(1, fayl_count):
    with open(f"BioTxt/{i}.txt", "r", encoding="utf-8-sig") as f:
        matn = f.read()
    matnlar += matn
matnlar = matnlar.split()

suzlar = set()
for i in matnlar:
    if not i.isnumeric():
        suzlar.add(i)

suzlar = list(suzlar)

counter = Counter(matnlar)
chastotasi = [counter[i] for i in suzlar]

juftlik = list(zip(suzlar, chastotasi))
juftlik.sort(key=lambda x: x[1], reverse=True)

suzlar, chastotasi = zip(*juftlik)

print("berilgan matnlardagi eng ko'p uchraga 5 so'zlar:")
for i in range(5):
    print(f"{suzlar[i]} so'zi {chastotasi[i]} marta")
