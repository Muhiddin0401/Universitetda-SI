# IGPKBEAZ0O — (musobaqa masalasi)
# https://robocontest.uz/tasks/IGPKBEAZ0O

name = input()
name2 = ""
for i in range(len(name)):
    if name[i].isupper():
        name2 += name[i].lower()
    else:
        name2 += name[i].upper()
print(f"PIIMA olimpiadasiga xush kelibsiz, {name2}!")
