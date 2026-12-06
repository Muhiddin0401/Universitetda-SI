# A0002 — Dasturchilar kuni
# https://robocontest.uz/tasks/A0002

year = int(input())

def kabisami(year):
    if year % 400 == 0 or (year%4==0 and year%100!=0):
        return True
    else:
        return False

true_year = "0" * (4-len(str(year))) + str(year)
if kabisami(year):
    print(f"12/09/{true_year}")
else:
    print(f"13/09/{true_year}")
