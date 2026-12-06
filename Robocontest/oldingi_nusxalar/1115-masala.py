from operator import truediv

l, r = map(int,input().split())
count = 0
for i in range(l,r+1):
    st = str(i)
    if "0" in st:
        continue
    tr = True
    for j in range(len(st)):
        if i%int(st[j])!=0:
            tr = False
            break
    if tr == True:
        count += 1
print(count)
