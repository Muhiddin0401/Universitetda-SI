from pathlib import Path

fayl = Path("BioTxt")
fayl_count = sum(1 for f in fayl.iterdir() if f.is_file())

fayllar = []
matnlar = []
for i in range(1, fayl_count):
    with open(f"BioTxt/{i}.txt", "r", encoding="utf-8") as f:
        matn = f.read().split()
    fayllar.append(f"{i}.txt")
    matnlar.append(matn)

boyliklar_hajmlari = []
for i in matnlar:
    boylik = []
    for j in i:
        if j not in boylik:
            boylik.append(j)
    boyliklar_hajmlari.append((len(boylik)))

print(f"Eng boy matn: {fayllar[boyliklar_hajmlari.index(max(boyliklar_hajmlari))]} va uning boyligi {max(boyliklar_hajmlari)}")
