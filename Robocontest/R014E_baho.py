# R014E — Baho
# https://robocontest.uz/tasks/R014E

b=int(input())
if b<38:
    print(b)
else: 
    if b%5>=3:
        print((b//5+1)*5)
    else: print(b)
