# A0004 — Yolg'iz son
# https://robocontest.uz/tasks/A0004

n=input()
numbers = list(map(int,input().split()))
for i in numbers:
    if numbers.count(i) == 1:
        print(i)
        break
