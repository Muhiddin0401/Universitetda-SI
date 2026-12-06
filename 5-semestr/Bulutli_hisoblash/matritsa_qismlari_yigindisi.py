import random

"""a-misol"""
# matrit = []
# for i in range(9):
#     matrit.append([])
#     for j in range(9):
#         matrit[i].append(random.randint(1, 10))
# print(matrit)
#
# summa = 0
#
# for i in range(9):
#     for j in range(9):
#         if i+j==9:
#             summa += matrit[i][j]
# summa -= (matrit[0][0]+matrit[8][0]+matrit[0][8]+matrit[8][8])
# print(summa)

# """b-misol"""
# matrit = []
# for i in range(9):
#     matrit.append([])
#     for j in range(9):
#         matrit[i].append(random.randint(1, 10))
# print(matrit)
#
# summa = 0
#
# for i in range(9):
#     for j in range(9):
#         if (i+j<=9 and j>=i) or (i+j>9 and i>=j):
#             summa += matrit[i][j]
# summa -= matrit[5][5]
# print(summa)

matrit = []
n = 5
for i in range(n):
    matrit.append([])
    for j in range(n):
        matrit[i].append(random.randint(1, 1))
print(matrit)

summa = 0

for i in range(n):
    for j in range(n):
        if i==n-1 or j==n-1 or i==0 or j==0:
            summa += matrit[i][j]
print(summa)

summa = 0
for i in range(n):
    for j in range(n):
        if (i+j<=n and j>=i) or (i+j>n and i>=j):
            summa += matrit[i][j]
print(summa)