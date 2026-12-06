# A0016 — Nuqta
# https://robocontest.uz/tasks/A0016

n=int(input())
for i in range(n):
  x1,y1,x2,y2=map(int, input().split())
  x3=x2*2-x1
  y3=y2*2-y1
  print(x3, y3)
