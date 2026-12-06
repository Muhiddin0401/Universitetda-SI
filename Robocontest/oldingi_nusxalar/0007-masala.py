yil=int(input())

yil2=str(yil)
if yil<10:
    yil2 = "000" + yil2
elif yil<100:
    yil2 = "00" + yil2
elif yil<1000:
    yil2 = "0" + yil2
if (yil%4==0 and yil%100!=0) or (yil%400==0):
  print(f"12/09/{yil2}")
else:
  print(f"13/09/{yil2}")