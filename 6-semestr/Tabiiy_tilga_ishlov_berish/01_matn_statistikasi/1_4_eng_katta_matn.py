from pathlib import Path

fayl = Path("BioTxt")

fayl_count = sum(1 for f in fayl.iterdir() if f.is_file())

matnlar = []
fayllar = []
for i in range(1, fayl_count):
    with open(f"BioTxt/{i}.txt", "r", encoding="utf-8-sig") as f:
        matn = f.read().split()
    matnlar.append(matn)
    fayllar.append(f"{i}.txt")

hajmlar = []
for i in matnlar:
    hajmlar.append(len(i))

juftliklar = list(zip(fayllar, hajmlar))
juftliklar.sort(key=lambda x: x[1], reverse=True)

fayllar, hajmlar = zip(*juftliklar)

print(f"Eng katta fayl: {fayllar[0]}; undagi so'zlar soni: {hajmlar[0]}")
print(f"Eng kichik fayl: {fayllar[-1]}; undagi so'zlar soni: {hajmlar[-1]}")
