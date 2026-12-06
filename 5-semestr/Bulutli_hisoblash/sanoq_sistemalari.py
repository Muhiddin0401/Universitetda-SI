def ondan_ikkiga(son):
    sanoq_2 = ""
    while son > 0:
        sanoq_2 = str(son % 2) + sanoq_2
        son //= 2
    return sanoq_2

def ondandan_sakkizga(n):
    sanoq_8 = ""
    while n > 0:
        sanoq_8 = str(n % 8) + sanoq_8
        n //= 8
    return sanoq_8

def ondan_on_oltilikka(n):
    namuna = "0123456789ABCDEF"
    sanoq_16 = ""
    while n > 0:
        sanoq_16 = namuna[n % 16] + sanoq_16
        n //= 16
    return sanoq_16

print(ondan_ikkiga(16))
print(ondandan_sakkizga(96))
print(ondan_on_oltilikka(31))