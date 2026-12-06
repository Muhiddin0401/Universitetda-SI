from pathlib import Path

fayl = Path("BioTxt")
fayl_count = sum(1 for f in fayl.iterdir() if f.is_file())

fayllar = []
matnlar = []
for i in range(1, fayl_count):
    with open(f"BioTxt/{i}.txt", "r", encoding="utf-8") as f:
        matn = f.read().split("\n")
    fayllar.append(f"{i}.txt")
    matnlar.append(matn)

urtachalar = []
for i in matnlar:
    sum = 0
    for j in i:
        sum += len(j)
    urtacha = sum / len(i)
    urtachalar.append(urtacha)


juftliklar = list(zip(fayllar, urtachalar))
juftliklar.sort(key=lambda x: x[1], reverse=True)

fayllar, urtachalar = zip(*juftliklar)

print("Matnlardagi qatorlar uzunligi o'rtachasi(kamayish tartibida):")
for i in range(len(fayllar)):
    print(f"{fayllar[i]} matnidagi qatorlar uzunligi o'rtachasi => {urtachalar[i]}")