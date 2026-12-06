def taxtani_chop_et(taxta):
    for i in range(3):
        print(" | ".join(taxta[i * 3:(i + 1) * 3]))
        if i < 2:
            print("---------")


def galabani_tekshir(taxta, oyinchi):
    galaba_shartlari = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
    return any(taxta[a] == taxta[b] == taxta[c] == oyinchi for a, b, c in galaba_shartlari)


def minimax(taxta, chuqurlik, yurish):
    if galabani_tekshir(taxta, 'O'):
        return 10 - chuqurlik
    if galabani_tekshir(taxta, 'X'):
        return chuqurlik - 10
    if ' ' not in taxta:
        return 0

    if yurish:
        eng_yaxshi_ball = -float('inf')
        for i in range(9):
            if taxta[i] == ' ':
                taxta[i] = 'O'
                ball = minimax(taxta, chuqurlik + 1, False)
                taxta[i] = ' '
                eng_yaxshi_ball = max(ball, eng_yaxshi_ball)
                return eng_yaxshi_ball
    else:
        eng_yaxshi_ball = float('inf')
        for i in range(9):
            if taxta[i] == ' ':
                taxta[i] = 'X'
                ball = minimax(taxta, chuqurlik + 1, True)
                taxta[i] = ' '
                eng_yaxshi_ball = min(ball, eng_yaxshi_ball)
        return eng_yaxshi_ball


def eng_yaxshi_yurish(taxta):
    eng_yaxshi_ball = -float('inf')
    yurish = -1
    for i in range(9):
        if taxta[i] == ' ':
            taxta[i] = 'O'
            ball = minimax(taxta, 0, False)
            taxta[i] = ' '
            if ball > eng_yaxshi_ball:
                eng_yaxshi_ball = ball
                yurish = i
    return yurish


def oyinni_boshla():
    taxta = [' '] * 9
    taxtani_chop_et(taxta)

    for _ in range(9):
        yurish = int(input("Sizning yurishingiz (1-9): ")) - 1
        if taxta[yurish] != ' ':
            print("Bu joy band! Qayta urinib ko'ring.")
            continue
        taxta[yurish] = 'X'
        if galabani_tekshir(taxta, 'X'):
            taxtani_chop_et(taxta)
            print("Siz g'alaba qozondingiz! 🎉")
            return

        if ' ' not in taxta:
            print("Durrang!")
            return

        print("Kompyuter o'ylamoqda...")
        yurish = eng_yaxshi_yurish(taxta)
        taxta[yurish] = 'O'

        taxtani_chop_et(taxta)
        if galabani_tekshir(taxta, 'O'):
            print("Kompyuter yutdi! 😢")
            return
    print("Durrang!")

oyinni_boshla()