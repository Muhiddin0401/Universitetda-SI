# R032H — Ayniyat
# https://robocontest.uz/tasks/R032H

n=int(input())
sum = (n//10) * 2
if n%10 >= 3 and n%10<7:
    sum +=1
elif n%10>=7:
    sum+=2
print(sum)
