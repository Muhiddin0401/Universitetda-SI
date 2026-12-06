# R001D — Natural son
# https://robocontest.uz/tasks/R001D

b = ["", "bir", "ikki", "uch", "to'rt", "besh", "olti", "yetti", "sakkiz", "to'qqiz"]
o = ["", "o'n", "yigirma", "o'ttiz", "qirq", "ellik", "oltmish", "yetmish", "sakson", "to'qson"]
birlik = ["", "ming", "million", "milliard"]

def uch_xona(s):
    r = []
    if s >= 100:
        r.append(b[s // 100])
        r.append("yuz")
    if s % 100 // 10:
        r.append(o[s % 100 // 10])
    if s % 10:
        r.append(b[s % 10])
    return r

n = int(input())

natija = []
i = 0
while n > 0:
    g = n % 1000
    if g:
        qism = uch_xona(g)
        if birlik[i]:
            qism.append(birlik[i])
        natija = qism + natija
    n //= 1000
    i += 1
print(' '.join(natija))
