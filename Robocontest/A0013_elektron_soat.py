# A0013 — Elektron soat
# https://robocontest.uz/tasks/A0013

sek = int(input()) % 86400
hour = str(sek//3600)
minute = "00" + str(sek%3600//60)
second = "00" + str(sek%60)
t = hour + ":" + minute[-2:] + ":" +second[-2:]
print(t)
