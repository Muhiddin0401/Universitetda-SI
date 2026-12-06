# R041A — Shifrlash 1
# https://robocontest.uz/tasks/R041A

x=input()
print(len(x))
for h in x:
    print(bin(ord(h))[2:])
