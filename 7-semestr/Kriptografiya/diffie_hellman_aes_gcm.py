a = secrets.randbelow(P - 3) + 2  # Ali maxfiy soni

b = secrets.randbelow(P - 3) + 2  # Vali maxfiy soni

A = pow(g, a, P)  # Ali ochiq yuboradi

B = pow(g, b, P)  # Vali ochiq yuboradi

K_ali = pow(B, a, P)

K_vali = pow(A, b, P)

print("Kalitlar teng:", K_ali == K_vali)


def aes_kalit(K):  # 2048 bit → 32 bayt

    return HKDF(algorithm=hashes.SHA256(), length=32,

                salt=None, info=b"9-amaliy").derive(

        K.to_bytes(256, "big"))


kalit_ali, kalit_vali = aes_kalit(K_ali), aes_kalit(K_vali)

nonce = secrets.token_bytes(12)

shifr = AESGCM(kalit_ali).encrypt(nonce, "Salom, Vali!".encode(), None)

print("Vali ochdi:", AESGCM(kalit_vali).decrypt(nonce, shifr, None).decode()) 