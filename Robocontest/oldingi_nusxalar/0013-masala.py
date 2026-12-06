n,k = map(int, input().split())
if n <= 1:
    print(1)
else:
    print(k**(n-1)+1)