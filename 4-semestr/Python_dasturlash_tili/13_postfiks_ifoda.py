# 10-misol
# 2+(25-40)^2*2
def postifiks(ifoda):
    operator_darajasi = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
    char = []
    son = ""
    for i in range(len(ifoda)):
        if ifoda[i].isdigit():
            son += ifoda[i]
        else:
            if son != "":
                char.append(son)
                son = ""
            if ifoda[i] != " ":
                char.append(ifoda[i])
    if son:
        char.append(son)
    print(char)

    belgilar = []
    natija = ""

    for i in char:
        if i.isdigit() or i.isnumeric():
            natija += i + " "
        elif i == "(":
            belgilar.append(i)
        elif i == ")":
            while belgilar and belgilar[-1] != "(":
                natija += belgilar.pop() + " "
            belgilar.pop()
        else:
            while belgilar and belgilar[-1] != "(" and operator_darajasi.get(i, 0) <= operator_darajasi.get(belgilar[-1], 0):
                natija += belgilar.pop() + " "
            belgilar.append(i)
        print(belgilar)

    while belgilar:
        natija += belgilar.pop() + " "

    print("Postfiks ko'rinishi: ", natija.strip())

ifoda = input("Ifodani kiriting: ")
postifiks(ifoda)