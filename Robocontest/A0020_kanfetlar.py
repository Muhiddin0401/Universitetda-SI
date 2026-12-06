# A0020 — Kanfetlar
# https://robocontest.uz/tasks/A0020

for i in range(int(input())):
    n, k = map(int, input().split())
    s = n+k-1
    m1 = k
    m2 = n-1
    res = 1
    for i in range(max(m1, m2)+1, s+1):
        res *= i
    for i in range(1, min(m1, m2)+1):
        res//=i
    print(int(res)%1000000007)
