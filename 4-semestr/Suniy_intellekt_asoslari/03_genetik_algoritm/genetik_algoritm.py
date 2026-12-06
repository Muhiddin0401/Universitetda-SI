import random

populyatsiya_hajmi = int(input("Populatsiya_hajmi: "))
gen_soni = 4
chegara = [1, 30]
mutatsiya_ehtimolligi = 0.2
avlod_davomiyligi = int(input("Avlod topish darajasi: "))

def moslik(shaxs):
    a, b, c, d = shaxs
    natija = a + 2*b + 3*c + 4*d
    return abs(natija - 30)

def populatsiya_yaratish():
    populatsiya = []
    for _ in range(populyatsiya_hajmi):
        shaxs = [
            random.randint(chegara[0], chegara[1]),
            random.randint(chegara[0], chegara[1]),
            random.randint(chegara[0], chegara[1]),
            random.randint(chegara[0], chegara[1])
        ]
        populatsiya.append(shaxs)
    return populatsiya

def tanlash(populatsiya):
    return sorted(populatsiya, key=moslik)[:populyatsiya_hajmi//2+1]

def ota_tanlash(yangi_populatsiya):
    s = 0
    for i in range(len(yangi_populatsiya)):
        s += 1 / moslik(yangi_populatsiya[i])
    ehtimollar = []
    for i in range(len(yangi_populatsiya)):
        ehtimollar.append((1 / moslik(yangi_populatsiya[i])) / s)
    indekslar = list(range(len(yangi_populatsiya)))
    tanlangan_indekslar = sorted(indekslar, key=lambda i: ehtimollar[i], reverse=True)
    ota1 = yangi_populatsiya[tanlangan_indekslar[0]]
    ota2 = yangi_populatsiya[tanlangan_indekslar[1]]
    return ota1, ota2

def avlod_yaratish(ota, ona):
    ajratma = random.randint(1, gen_soni-1)
    bola1 = ota[:ajratma] + ona[ajratma:]
    bola2 = ona[:ajratma] + ota[ajratma:]
    return bola1, bola2

def mutatsiya(shaxs):
    for i in range(gen_soni):
        if random.random() < mutatsiya_ehtimolligi:
            shaxs[i] = random.randint(chegara[0], chegara[1])
    return shaxs

def genetik_algoritm():
    populatsiya = populatsiya_yaratish()

    for avlod in range(avlod_davomiyligi):
        tanlanganlar = tanlash(populatsiya)

        eng_yaxshi_shaxs = tanlanganlar[0]
        eng_yaqin_moslik = moslik(eng_yaxshi_shaxs)

        if eng_yaqin_moslik == 0:
            e = eng_yaxshi_shaxs
            print(f"Yechim topildi!!! Avlod: {avlod}")
            print(f"Yechim: a={e[0]}, b={e[1]}, c={e[2]}, d={e[3]}")
            print(f"Tenglama: {e[0]} + 2 * {e[1]} + 3 * {e[2]} + 4 * {e[3]} = 30")
            return eng_yaxshi_shaxs

        yangi_populatsiya = tanlanganlar.copy()

        ota1, ota2 = ota_tanlash(tanlanganlar)

        for shaxs in tanlanganlar:
            bola1, bola2 = avlod_yaratish(ota1, shaxs)
            bola1 = mutatsiya(bola1)
            bola2 = mutatsiya(bola2)
            yangi_populatsiya.append(bola1)
            yangi_populatsiya.append(bola2)

            bola1, bola2 = avlod_yaratish(ota2, shaxs)
            bola1 = mutatsiya(bola1)
            bola2 = mutatsiya(bola2)
            yangi_populatsiya.append(bola1)
            yangi_populatsiya.append(bola2)

            bola1, bola2 = avlod_yaratish(ota3, shaxs)
            bola1 = mutatsiya(bola1)
            bola2 = mutatsiya(bola2)
            yangi_populatsiya.append(bola1)
            yangi_populatsiya.append(bola2)

        yangi_populatsiya = sorted(yangi_populatsiya, key=moslik)
        populatsiya = yangi_populatsiya[:populyatsiya_hajmi]
        print(f"{avlod+1} - avlod: {populatsiya}")
        pauza = input()

    eng_yaxshi_shaxs = populatsiya[0]
    e = eng_yaxshi_shaxs
    print("Yechim topilmadi!!! Lekin eng yaqin natija:")
    print(f"Yechim: a={e[0]}, b={e[1]}, c={e[2]}, d={e[3]}")
    print(f"Tenglama: {e[0]} + 2 * {e[1]} + 3 * {e[2]} + 4 * {e[3]} = {e[0] + 2 * e[1] + 3 * e[2] + 4 * e[3]}")
    return eng_yaxshi_shaxs

if __name__ == '__main__':
    genetik_algoritm()