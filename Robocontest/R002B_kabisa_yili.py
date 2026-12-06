# R002B — Kabisa yili
# https://robocontest.uz/tasks/R002B

y=int(input())
if (y%4==0 and y%100!=0) or y%400==0:print("Kabisa yili")
else:print("Kabisa yili emas")
