# M001A — Variant
# https://robocontest.uz/tasks/M001A

n=int(input())
sum=1
for i in range(n):
    l, r = map(int, input().split())
    if l<=0 and r>=0:
        sum *= (abs(l-r))
    else:
        sum *= (abs(l-r)+1)
print(sum%1000000007)
