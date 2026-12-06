# R006C — K-kichik son
# https://robocontest.uz/tasks/R006C

N=int(input())
mas = list(map(int, input().split()))
k=int(input())
# mas2 = mas.copy()
# for i in range(1,k+1):
#     # if N % i == 0:
#     #     mas2 = mas.copy()
#     minn = min(mas2)
#     mas2.pop(mas2.index(min(mas2)))
#     # print(mas2)
# print(minn)
print(sorted(mas)[k-1])
