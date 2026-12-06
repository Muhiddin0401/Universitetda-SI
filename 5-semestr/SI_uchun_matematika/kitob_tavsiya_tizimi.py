import json

def moslik(tal, kit):
    # Manhettan masofasi
    return sum(abs(tal[i] - kit[i]) for i in range(len(tal)))

with open("OSITT.json", "r", encoding="utf-8") as f:
    kitoblar = json.load(f)

mezonlar = ["matematika", "fizika", "dasturlash", "til", "tarix"]

print("Quyidagi mezonlar bo'yicha qiziqish darajangizni (1-5) ballda belgilang:")

talaba = []
for m in mezonlar:
    talaba.append(int(input(f"{m}: ")))

# Har bir kitobga moslikni hisoblaymiz
natijalar = []
for kitob in kitoblar:
    baho_vector = [kitob["baholar"][m] for m in mezonlar]
    mos = moslik(talaba, baho_vector)
    natijalar.append((kitob["nomi"], mos))

# Moslik bo‘yicha sortlash (eng kichik moslik → eng mos kitob)
natijalar.sort(key=lambda x: x[1])

print("\nTavsiya qilingan kitoblar (moslik bo‘yicha tartiblangan):")
for nomi, mos in natijalar:
    print(f"{nomi} → moslik balli: {mos}")
