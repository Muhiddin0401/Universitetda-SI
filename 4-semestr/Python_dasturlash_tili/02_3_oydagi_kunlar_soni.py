oy = int(input())
kun = "Bunday tartib raqamli oy yo'q"

match oy:
    case 1:
        kun = 31
    case 2:
        kun = 28
    case 3:
        kun = 31
    case 4:
        kun = 30
    case 5:
        kun = 31
    case 6:
        kun = 30
    case 7:
        kun = 31
    case 8:
        kun = 31
    case 9:
        kun = 30
    case 10:
        kun = 31
    case 11:
        kun = 30
    case 12:
        kun = 31

print(kun,"kun bor")
