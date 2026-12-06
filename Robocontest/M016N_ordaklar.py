# M016N — O‘rdaklar
# https://robocontest.uz/tasks/M016N

n,m=map(int,input().split())
if m%2==1:
    print(-1)
else: 
    print(n+1+m//2)
