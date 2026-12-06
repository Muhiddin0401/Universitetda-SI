# R001E — G'aroyib son
# https://robocontest.uz/tasks/R001E

def sum_son(son):
    s=0
    while son!=0:
        s += son % 10
        son //= 10
    return s

N=int(input())
count=0
for i in range(1, 10**12):
    if i % (sum_son(i) * sum_son(i)) == 0:
        count+=1
    if count == N:
        print(i)
        break
