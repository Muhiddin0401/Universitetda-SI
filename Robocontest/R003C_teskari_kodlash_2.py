# R003C — Teskari kodlash 2
# https://robocontest.uz/tasks/R003C

res = ""
for t in range(int(input())):
    n, m = map(int, input().split())
    s = sum([i for i in range(1, n+1)])
    if s==m:
        res+= '1'
    else:
        res += '0'
print(res)
