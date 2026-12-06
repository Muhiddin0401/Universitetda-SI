with open(f"BioTxt/1.txt", "r", encoding="utf-8-sig") as f:
    matn = f.read().split()

bigramlar = []
barcha_bigramlar = []
for i in range(len(matn) - 1):
    bigram = matn[i] + " " + matn[i + 1]

    barcha_bigramlar.append(bigram)
    if bigram not in bigramlar:
        bigramlar.append(bigram)

chastotasi = []
for i in bigramlar:
    chastotasi.append(barcha_bigramlar.count(i))

juftlik = list(zip(bigramlar, chastotasi))
juftlik.sort(key=lambda x: x[1], reverse=True)

bigramlar, chastotasi = zip(*juftlik)

print("Eng ko'p uchragan 10 bigram:\n")
for i in range(10):
    print(f"{bigramlar[i]} => {chastotasi[i]} marta")
