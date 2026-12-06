# M011B — 2-max
# https://robocontest.uz/tasks/M011B

n=input()
l=list(map(int, input().split()))
l.pop(l.index(max(l)))
print(max(l))
