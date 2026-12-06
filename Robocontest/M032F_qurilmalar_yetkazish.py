# M032F — Qurilmalar yetkazish
# https://robocontest.uz/tasks/M032F

n=int(input())
k=int(input())
if n%k==0:
    print(n//k)
else: print(n//k + 1)
