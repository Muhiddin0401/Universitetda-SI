import numpy as np

# Kirish ma'lumotlari
X = np.array([
    [0, 0, 0],
    [1, 0, 1],
    [0, 1, 0],
    [0, 0, 1],
    [1, 1, 0],
    [0, 1, 1],
    [1, 1, 1]
])

# Chiquvchi natijalar (label)
y = np.array([0, 1, 0, 0, 1, 1, 1])

# Boshlang‘ich qiymatlar
vaznlar = np.zeros(X.shape[1])
ogish = 0
qadam = 0.1
davrlar_soni = 10

ns = 0
# O‘qitish jarayoni
for _ in range(davrlar_soni):
    for i in range(len(X)):
        yigindi = np.dot(X[i], vaznlar) + ogish
        taxmin = 1 if yigindi > 0 else 0
        xato = y[i] - taxmin
        if xato == 0:
            ns += 1
        else:
            ns = 0
        if ns == len(X):
            print("Davrlar_soni =", _)
            break
        vaznlar += qadam * xato * X[i]
        ogish += qadam * xato

print("Organilgan vaznlar:", vaznlar)
print("Organilgan og‘ish:", ogish)

# Barcha 8 ta misol uchun sinov natijasi
print("\nBarcha sinov natijalari:")
for i in range(len(X)):
    natija = np.dot(X[i], vaznlar) + ogish
    chiqish = 1 if natija > 0 else 0
    print(f"Kirish: {X[i]} -> Chiqish: {chiqish}, Haqiqiy: {y[i]}")

print("======")
kirish =  [1, 0, 0]
natija = np.dot(kirish, vaznlar) + ogish
chiqish = 1 if natija > 0 else 0
print(f"Kiritilgan qiymat: {kirish} → Model natijasi: {chiqish}")
