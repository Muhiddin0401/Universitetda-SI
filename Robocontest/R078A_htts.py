# R078A — HTTS
# https://robocontest.uz/tasks/R078A

n=input()
r = "Yes"
if len(n) % 2 == 0:
    r = "No"
for l in range(len(n)):
    if int(n[l]) % 2 == 0:
        r = "No"
print(r)
