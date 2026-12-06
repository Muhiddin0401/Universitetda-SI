# R015A — Kinguru
# https://robocontest.uz/tasks/R015A

x1,v1,x2,v2 = map(int, input().split())
res = "NO"
if v1> v2:
    while x1 <= x2:
        x1 += v1
        x2 += v2
        if x1 == x2:
            res = "YES"
print(res)
