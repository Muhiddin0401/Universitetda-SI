# M007B — Bayroq
# https://robocontest.uz/tasks/M007B

n=int(input())
a=0
b=2
for i in range(n-1):
    a,b=b,a+b
print(b)
