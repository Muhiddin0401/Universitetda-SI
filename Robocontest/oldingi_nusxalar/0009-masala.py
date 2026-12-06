n=int(input())
massiv=(input().split())
count = []
for i in range(n):
    count.append(massiv.count(massiv[i]))
index = count.index(min(count))
print(massiv[index])