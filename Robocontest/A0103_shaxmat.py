# A0103 — Shaxmat
# https://robocontest.uz/tasks/A0103

n = int(input())
sum = 2
c = 2
for i in range(2, n+1):
    if i % 2 == 1:
        sum += c
        c += 1

    else:
        sum += c
print(sum)
