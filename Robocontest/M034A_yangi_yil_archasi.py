# M034A — Yangi yil archasi
# https://robocontest.uz/tasks/M034A

n=int(input())
for i in range(n):
    h,d,g=map(int,input().split())
    if (h>=200 and h<=300) and (d>=50) and (g>=150):
        print("Yes")
    else:
        print("No")
