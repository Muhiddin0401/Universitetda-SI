# A0006 — O'yin
# https://robocontest.uz/tasks/A0006

import math

n = int(input())
prime_numbers = [2]

for i in range(3, n+1, 2):
    is_prime = True
    for j in range(2, int(math.sqrt(i)) + 1):
        if i % j == 0:
            is_prime = False
            break
    if is_prime:
        prime_numbers.append(i)

if len(prime_numbers) % 2 == 1:
    print("Ali")
else:
    print("Bobur")
