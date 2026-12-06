""" SEHRLI KVADRAT KODI """
def odd_magic_square(n):
    """Toq o'lchamli sehrli kvadrat yaratadi (Siam metod)."""
    square = [[0] * n for _ in range(n)]
    i, j = 0, n // 2

    for num in range(1, n * n + 1):
        square[i][j] = num
        new_i = (i - 1) % n
        new_j = (j + 1) % n
        if square[new_i][new_j]:
            i = (i + 1) % n
        else:
            i, j = new_i, new_j

    return square

n = 9
sehrli_kvadrat = odd_magic_square(n)

for row in sehrli_kvadrat:
    print(row)