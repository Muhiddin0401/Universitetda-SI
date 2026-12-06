birlik = ["", "bir", "ikki", "uch", "to'rt", "besh", "olti", "yetti", "sakkiz", "to'qqiz"]
un = ["", "o'n", "yigirma", "o'ttiz", "qirq", "ellik", "oltmish", "yetmish", "sakson", "to'qson"]
nollar = ["", "ming", "million", "milliard", "trillion"]


def yuzlik(n):
    if n == 0:
        return ""

    natija = ""

    # Yuzlik
    if n >= 100:
        natija += birlik[n // 100] + " yuz"
        n %= 100
        if n:
            natija += " "

    # O'nlik
    if n >= 10:
        natija += un[n // 10]
        n %= 10
        if n:
            natija += " "

    # Birlik
    if n > 0:
        natija += birlik[n]

    return natija


n = int(input())

if n == 0:
    print("nol")
    exit()

yozuv = []
sikl = 0

while n > 0:
    qism = n % 1000
    if qism != 0:
        matn = yuzlik(qism)
        if nollar[sikl]:
            matn += " " + nollar[sikl]
        yozuv.append(matn)
    n //= 1000
    sikl += 1

natija = " ".join(reversed(yozuv))
print(natija)
