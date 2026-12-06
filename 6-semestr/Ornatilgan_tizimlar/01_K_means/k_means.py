import random
from math import sqrt
import matplotlib.pyplot as plt




def masofa(a, b):
    return sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2)

def urta_arifmetik(massiv):
    x = sum([j[0] for j in massiv]) / len(massiv)
    y = sum([j[1] for j in massiv]) / len(massiv)
    return [x, y]

def yaqinmi(a, b, eps=1e-6):
    return abs(a[0] - b[0]) < eps and abs(a[1] - b[1]) < eps

k = 2
n = 20
koor = [(random.randint(1, 9), random.randint(1, 9)) for _ in range(n)]
print(koor)

markaz_1 = koor[0]
markaz_1_massiv = []
markaz_2 = koor[n - 1]
markaz_2_massiv = []
print("markazlar: ", markaz_1, markaz_2)

while True:
    markaz_1_massiv = []
    markaz_2_massiv = []

    for i in koor:
        if masofa(markaz_1, i) <= masofa(markaz_2, i):
            markaz_1_massiv.append(i)
        else:
            markaz_2_massiv.append(i)

    print("1-markaz massivi: ", markaz_1_massiv)
    print("2-markaz massivi: ", markaz_2_massiv)

    eski_markaz_1 = markaz_1
    eski_markaz_2 = markaz_2

    markaz_1 = urta_arifmetik(markaz_1_massiv)
    markaz_2 = urta_arifmetik(markaz_2_massiv)

    print("Yangi markazlar:", markaz_1, markaz_2)

    if yaqinmi(eski_markaz_1, markaz_1) and yaqinmi(eski_markaz_2, markaz_2):
        break

print("Natija_1: ", markaz_1_massiv)
print("Natija_2: ", markaz_2_massiv)


x1, y1 = zip(*markaz_1_massiv)
x2, y2 = zip(*markaz_2_massiv)

plt.scatter(x1,y1, color = "red", label = "Klaster_1")
plt.scatter(x2,y2, color = "blue", label = "Klaster_2")

plt.scatter(markaz_1[0], markaz_1[1], color="black", marker="*", s=250, label="Markaz 1")
plt.scatter(markaz_2[0], markaz_2[1], color="green", marker="*", s=250, label="Markaz 2")

plt.legend()
plt.grid(True)
plt.show()