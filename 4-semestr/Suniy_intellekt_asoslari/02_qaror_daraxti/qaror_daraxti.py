import json

with open("qarorlar_daraxti.json", "r", encoding="utf-8") as fayl:
    daraxt = json.load(fayl)

def Qaror(daraxt, id):
    item = daraxt[id-1]
    if not item["is_barg"]:
        savol = item["shart"]
        print(savol)
        tanlovlar = item["tanlovlar"]
        for item2 in range(len(tanlovlar)):
            print(f"{item2 + 1}. {tanlovlar[item2]}")
        tanlov = int(input("Mos javobni tanlang: ")) - 1
        id = item["natijalar"][tanlov]
        return Qaror(daraxt, id)
    else:
        return print(item["natija"])

Qaror(daraxt, 1)

# for item in daraxt:
#     print(item)