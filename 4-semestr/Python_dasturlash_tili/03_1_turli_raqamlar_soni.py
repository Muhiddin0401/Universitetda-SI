n = input()
l = len(n)
a = [0,0,0,0,0,0,0,0,0,0]
for i in range(l):
    a[int(n[i])] += 1

s = 0
for i in range(10):
    if a[i] > 0:
        s+=1

print(f"{s} ta turli raqam")
    
