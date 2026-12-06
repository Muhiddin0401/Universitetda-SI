n=int(input())
massiv=(input().split())
count = []
for i in range(n):
    massiv[i]=int(massiv[i])
massiv[massiv.index(max(massiv))] = min(massiv)
print(max(massiv))