# R059D — Omonat
# https://robocontest.uz/tasks/R059D

n,a,m = map(int, input().split())
sum1 = n
sum2 = n
for i in range(1,m+1):
    if i%2==0:
        sum1 += a
        sum2 *= 2
    else: 
        sum1 *= 2
        sum2 += a
print(max(sum1, sum2))
