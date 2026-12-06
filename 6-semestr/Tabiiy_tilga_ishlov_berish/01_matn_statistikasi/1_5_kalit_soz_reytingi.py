from pathlib import Path

fayl = Path("BioTxt")
fayl_count = sum(1 for f in fayl.iterdir() if f.is_file())

kalit_suz = "замбуруғ"
matnlardagi_soni = []
fayllar = []

for i in range(1, fayl_count):
    with open(f"BioTxt/{i}.txt", "r", encoding="utf-8") as f:
        matn = f.read().split()
    fayllar.append(f"{i}.txt")
    matnlardagi_soni.append(matn.count(kalit_suz))

juftliklar = list(zip(fayllar, matnlardagi_soni))
juftliklar.sort(key=lambda x: x[1], reverse=True)

fayllar, matnlardagi_soni = zip(*juftliklar)

kup = max(matnlardagi_soni)
if kup == 0:
    print(f"{kalit_suz} so'zi biror matnda uchramagan")
else:
    print(f"\n{kalit_suz} so'zi uchraydigan matnlar:")
    for i in range(len(fayllar)):
        if matnlardagi_soni[i] != 0:
            print(f"{fayllar[i]} da {matnlardagi_soni[i]} marta")