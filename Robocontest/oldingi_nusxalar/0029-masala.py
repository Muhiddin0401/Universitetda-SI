def count_even_divisors(n: int) -> int:
    if n % 2 != 0:
        return 0
    count = 0
    limit = int(n ** 0.5)
    for d in range(1, limit + 1):
        if n % d == 0:
            d1 = d
            d2 = n // d
            if d1 % 2 == 0:
                count += 1
            if d2 != d1 and d2 % 2 == 0:
                count += 1
    return count


massiv = []
t = int(input())

for _ in range(t):
    n = int(input())
    massiv.append(count_even_divisors(n))

for x in massiv:
    print(x)
