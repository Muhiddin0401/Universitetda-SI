# R031B — Gugurt donalari va raqamlar
# https://robocontest.uz/tasks/R031B

def main():
    g=[6,2,5,5,4,5,6,3,7,6]
    son = input()
    sum = 0
    for s in son:
        sum += g[int(s)]
    print(sum)
main()
