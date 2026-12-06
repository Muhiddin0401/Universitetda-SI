# M009C — Sichqon va Mushuklar
# https://robocontest.uz/tasks/M009C

a,b,c = map(int, input().split())
m1 = abs(a-c)
m2 = abs(c-b)
if m1==m2:
    print("sichqon")
elif m1<m2: 
    print("1-mushuk")
else: 
    print("2-mushuk")
