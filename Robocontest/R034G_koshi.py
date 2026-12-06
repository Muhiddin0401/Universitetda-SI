# R034G — Koshi
# https://robocontest.uz/tasks/R034G

a,b=map(int,input().split())
if a/2+b/2 == float(pow(a*b, 0.5)):
    print("=")
elif a/2+b/2 > pow(a*b, 2):
    print('<')
else: print('>')
