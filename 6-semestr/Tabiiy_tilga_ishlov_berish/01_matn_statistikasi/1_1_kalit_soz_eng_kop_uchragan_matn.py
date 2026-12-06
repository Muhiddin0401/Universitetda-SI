from pathlib import Path

fayl = Path("BioTxt")
fayl_count = sum(1 for f in fayl.iterdir() if f.is_file())

kalit_suz = "экотизим"
matnlardagi_soni = []

for i in range(1, fayl_count):
    with open(f"BioTxt/{i}.txt", "r", encoding="utf-8") as f:
        matn = f.read().split()
    matn.count(kalit_suz)
    matnlardagi_soni.append(matn.count(kalit_suz))

kup = max(matnlardagi_soni)
if kup == 0:
    print(f"{kalit_suz} so'zi matnlarda biror marta uchramagan")
else:
    print(f"<{kalit_suz}> so'zi eng ko'p: {matnlardagi_soni.index(kup)+1}.txt va unda {max(matnlardagi_soni)} marta uchragan")