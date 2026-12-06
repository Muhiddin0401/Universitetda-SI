# M034F — Tadqiqotchi Fedya
# https://robocontest.uz/tasks/M034F

n=int(input())
c=list(map(int,input().split()))
p=[c[i]+i for i in range(n)]
q=[c[i]-i for i in range(n)]
print(max(max(p)-min(p), max(q)-min(q)))
