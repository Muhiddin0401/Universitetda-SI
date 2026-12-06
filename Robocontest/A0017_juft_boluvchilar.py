# A0017 — Juft bo'luvchilar
# https://robocontest.uz/tasks/A0017

t=int(input())
for i in range(t):
    n=int(input())
    count=0
    if n%2==0:
        count += 1
        for i in range(2,int(pow(n, 0.5)+1),1):
            if i%2==0 and n%i==0:
                count+=1
            if i!=(n/i) and (n/i) % 2==0:
                count+=1
    print(count)
