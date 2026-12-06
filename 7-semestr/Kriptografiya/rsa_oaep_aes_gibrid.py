
import os
from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

kalit = rsa.generate_private_key(public_exponent=65537, key_size=2048)
ochiq = kalit.public_key()
oaep = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()),
                    algorithm=hashes.SHA256(), label=None)
matn = ("Bu juda uzun matn. " * 1000).encode()

nums = ochiq.public_numbers()
print("n bit uzunligi :", nums.n.bit_length())
print("n xonalari     :", len(str(nums.n)))
print("e              :", nums.e)

for uzunlik in (190, 191):
    xabar = b"A" * uzunlik
    try:
        sh = ochiq.encrypt(xabar, oaep)
        print(f"{uzunlik} bayt -> OK, shifrmatn {len(sh)} bayt")
    except ValueError as xato:
        print(f"{uzunlik} bayt -> XATO: {xato}")

aes_kalit = AESGCM.generate_key(bit_length=256)
nonce = os.urandom(12)
shifrmatn = AESGCM(aes_kalit).encrypt(nonce, matn, None)
oralgan_kalit = ochiq.encrypt(aes_kalit, oaep)

kalit2 = kalit.decrypt(oralgan_kalit, oaep)
ochildi = AESGCM(kalit2).decrypt(nonce, shifrmatn, None)
print("Matn tiklandi    :", ochildi == matn)

print("Matn uzunligi    :", len(matn), "bayt")
print("Shifrmatn (AES)  :", len(shifrmatn), "bayt")
print("O'ralgan kalit   :", len(oralgan_kalit), "bayt")