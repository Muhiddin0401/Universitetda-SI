n=int(input())
y=0
for i in range(len(str(n))):
  y+=int(str(n)[i])
if len(str(n))!=9 or str(n)[0]==0 or y%2==0:
  print("no")
else:
  print("yes")