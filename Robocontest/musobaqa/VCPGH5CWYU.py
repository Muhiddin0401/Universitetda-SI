# VCPGH5CWYU — (musobaqa masalasi)
# https://robocontest.uz/tasks/VCPGH5CWYU

n = int(input())
result = []
for i in range(n):
    m = int(input())
    mas = map(int, input().split())
    mas = sorted(mas)
    res = 'YES'
    for j in range(m - 1):
        if mas[j] == mas[j + 1]:
            res = 'NO'
            break
    result.append(res)

for i in result:
    print(i)
