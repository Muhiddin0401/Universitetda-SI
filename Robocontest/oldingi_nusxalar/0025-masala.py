time = int(input())
time %= 86400
soat = time // 3600
minut = time % 3600 // 60
sekund = time % 60
timer = f"{soat}:"
if minut < 10:
    timer += "0" + str(minut)
elif minut == 0:
    timer += "00"
else:
    timer += str(minut)
timer += ":"
if sekund < 10:
    timer += "0" + str(sekund)
elif sekund == 0:
    timer += "00"
else:
    timer += str(sekund)

print(timer)