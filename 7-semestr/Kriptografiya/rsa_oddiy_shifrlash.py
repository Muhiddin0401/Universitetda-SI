p, q = 17, 19
n = p * q
phi = (p - 1) * (q - 1)
assert n > 255, "p va q ni kattaroq oling"
e = 5
d = pow(e, -1, phi)


def shifrlash(matn):
    return [pow(m, e, n) for m in matn.encode()]


def ochish(shifr):
    return bytes(pow(c, d, n) for c in shifr).decode()


matn = input("Matn kiriting: ")
shifr = shifrlash(matn)

print("Ochiq kalit:", (e, n))
print("Yopiq kalit:", (d, n))
print("Shifrlangan:", shifr)
print("Ochilgan:   ", ochish(shifr))