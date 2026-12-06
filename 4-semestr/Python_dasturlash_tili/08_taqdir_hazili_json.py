# 10-misol
import json

def taqdir_xazili(shaxslar):
    for i in shaxslar:
        for j in shaxslar:
            if shaxslar.index(i) <= shaxslar.index(j):
                if i["Shahar"] != j["Shahar"] and i["Manzil"] == j["Manzil"]:
                    print(f"{i["Familiya"]} va {j["Familiya"]} lar taqdir xaziliga mos")

with open('08_shaxslar.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

taqdir_xazili(data)