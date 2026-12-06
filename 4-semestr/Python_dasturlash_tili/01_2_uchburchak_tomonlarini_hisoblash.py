from math import *

x = int(input("x = "))
y = int(input("y = "))
z = int(input("z = "))
r = int(input("r = "))

a1 = r/tg(x/2)
b1 = r/tg(y/2)
c1 = r/tg(z/2)

a = a1+b1
b = b1+c1
c = a1+c1
