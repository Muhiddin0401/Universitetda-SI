# O'yin taxtasi
taxta = [' ' for _ in range(9)]  # 3x3 taxtani bo'sh joylar bilan yaratamiz

# Taxtani chizish funksiyasi
def taxtani_chizish():
    print(f"{taxta[0]} | {taxta[1]} | {taxta[2]}")
    print("--+---+--")
    print(f"{taxta[3]} | {taxta[4]} | {taxta[5]}")
    print("--+---+--")
    print(f"{taxta[6]} | {taxta[7]} | {taxta[8]}")
    print("\n")

# G'olibni aniqlash funksiyasi
def golibni_tekshirish():
    # G'olib chiqishi mumkin bo'lgan 8 ta holat
    golib_ishoralar = [
        [0, 1, 2],  # Gorizontal 1
        [3, 4, 5],  # Gorizontal 2
        [6, 7, 8],  # Gorizontal 3
        [0, 3, 6],  # Vertikal 1
        [1, 4, 7],  # Vertikal 2
        [2, 5, 8],  # Vertikal 3
        [0, 4, 8],  # Diagonal
        [2, 4, 6]   # Diagonal
    ]
    
    # Har bir g'olib holatini tekshiramiz
    for holat in golib_ishoralar:
        a, b, c = holat
        if taxta[a] == taxta[b] == taxta[c] and taxta[a] != ' ':
            return taxta[a]  # G'olibni qaytarish (X yoki 0)
    
    return None  # Agar g'olib yo'q bo'lsa, None qaytariladi

# O'yin funksiyasi
def     oyin():
    current_player = 'X'  # Birinchi o'yinchi X
    for turn in range(9):
        taxtani_chizish()  # Har bir navbatda taxtani chizish
        print(f"O'yinchi {current_player}ning navbati")
        
        # Foydalanuvchidan joyni tanlash
        try:
            joy = int(input("Bo'sh joyni tanlang (1-9): ")) - 1  # 1-9 raqamlarini tanlash
            if taxta[joy] != ' ':
                print("Bu joy allaqachon to'ldirilgan. Boshqa joyni tanlang!")
                continue
        except (ValueError, IndexError):
            print("Noto'g'ri tanlov. Iltimos 1-9 oralig'ida raqam kiriting!")
            continue
        
        taxta[joy] = current_player  # Tanlangan joyga belgi qo'yish
        
        # G'olibni tekshirish
        winner = golibni_tekshirish()
        if winner:
            taxtani_chizish()  # G'olib aniqlanganda taxtani chizish
            print(f"O'yinchi {winner} g'olib bo'ldi!")
            break
        
        # O'yin tugashi uchun navbatni o'zgartirish
        current_player = '0' if current_player == 'X' else 'X'

    else:
        taxtani_chizish()
        print("O'yin durang bo'ldi!")

# O'yinni boshlash
oyin()
