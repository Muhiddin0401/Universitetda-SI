# R047F — Fasllar
# https://robocontest.uz/tasks/R047F

n=int(input())
if n>2 and n<6:print("Spring")
elif n>5 and n<9:print("Summer")
elif n>8 and n<12:print("Autumn")
elif n==1 or n==2 or n==12:print("Winter")
else: print("Error")
