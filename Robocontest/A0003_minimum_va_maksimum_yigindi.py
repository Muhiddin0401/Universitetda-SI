# A0003 — Minimum va maksimum yig'indi
# https://robocontest.uz/tasks/A0003

numbers = list(map(int,input().split()))
print(sum(numbers)-max(numbers), sum(numbers)-min(numbers))
