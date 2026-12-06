import random

matrit = []
n = 10
for i in range(n):
    matrit.append(random.randint(1, 5))
print(matrit)

""" O'rta qiymat """
print("O`rta qiymat =>", sum(matrit)/len(matrit))

""" Moda """
hisob = [0]*max(matrit)
for i in matrit:
    hisob[i-1] += 1
print(hisob)

maxx = max(hisob)
for i in range(len(hisob)):
    if hisob[i] == maxx:
        print("Moda =>", i+1)

""" Mediana """
matrit.sort()
print(matrit)
if n % 2 == 1:
    print("Mediana =>",matrit[n//2])
else:
    print("Mediana =>",(matrit[n//2-1]+matrit[n//2])/2)

""" Dispersiya """
summa = 0
for i in matrit:
    urta_q = sum(matrit)/n
    summa += (urta_q - i)**2
print("Dispersiya =>", summa / n)