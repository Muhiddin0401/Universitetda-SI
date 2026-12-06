# R047C — Omadli chipta
# https://robocontest.uz/tasks/R047C

n=input()
res="NO"
if len(n)==6 and int(n[0])+int(n[1])+int(n[2])==int(n[3])+int(n[4])+int(n[5]):
    res="YES"
print(res)
