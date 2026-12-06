with open(f"BioTxt/1.txt", "r", encoding="utf-8-sig") as f:
    matn = f.read().split()

suzlar = []
for i in matn:
    if i not in suzlar:
        suzlar.append(i)

chastotasi = []
for i in suzlar:
    chastotasi.append(matn.count(i))

juftlik = list(zip(suzlar, chastotasi))
juftlik.sort(key=lambda x: x[1], reverse=True)

# suzlar, chastotasi = zip(*juftlik)

print(juftlik)