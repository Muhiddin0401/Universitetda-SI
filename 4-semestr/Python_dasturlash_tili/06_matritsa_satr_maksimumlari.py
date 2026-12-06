# 10-misol
import random

ustun, qator = 10, 5

massiv = [[] for _ in range(qator)]

for i in range(qator):
    for j in range(ustun):
        massiv[i].append(random.randint(1, 100))

maxs_massiv = []
for i in massiv:
    maxs_massiv.append(max(i))
    print(f"{i} eng kattasi: {max(i)}")

print("\nNatja:")
maxs_massiv.sort()
print(maxs_massiv)