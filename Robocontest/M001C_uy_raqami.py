# M001C — Uy raqami
# https://robocontest.uz/tasks/M001C

a=int(input())
n1 = (a - (a//100-1)*100) / 2 + (a//100-1)*100
n2 = (a%100) / 2 + (a//100) *100
print(int(n1), int(n2))
