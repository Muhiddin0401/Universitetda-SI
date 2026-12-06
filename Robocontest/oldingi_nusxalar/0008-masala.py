a,b,c,d,e=map(int,input().split())
minn = min(a,b,c,d,e)
maxx = max(a,b,c,d,e)
summ = a+b+c+d+e
print(summ-maxx,summ-minn)