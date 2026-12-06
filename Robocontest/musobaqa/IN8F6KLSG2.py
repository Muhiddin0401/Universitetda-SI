# IN8F6KLSG2 — (musobaqa masalasi)
# https://robocontest.uz/tasks/IN8F6KLSG2

name = input()
name2 = ""
if not name[0].isupper():
    name2 += name[0].upper() + name[1:]
else:
    name2 = name
print(f"PIIMA olimpiadasiga xush kelibsiz, {name2}!")
