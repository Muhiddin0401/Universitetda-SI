# R042A — Imtihon daftarlari
# https://robocontest.uz/tasks/R042A

n=int(input())
mas=list(map(int, input().split()))
mas2 = mas.copy()
if mas == sorted(mas2):
    print("YES")
else: 
    print("NO")
