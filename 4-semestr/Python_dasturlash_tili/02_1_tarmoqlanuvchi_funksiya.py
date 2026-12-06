from math import *

x = int(input())

if x<0:
    print(ctg(x)+pow(1+abs(x-2),0.5))
elif 0<=x and x<=1:
    print(pow(5.12+x,1/3)+sin(pi))
else:
    print(3*x+sin(pi*x))
    
