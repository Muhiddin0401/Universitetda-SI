massiv = []
for i in range(int(input())):
    x1,y1,x2,y2 = map(int, input().split())
    massiv.append([2*x2-x1,2*y2-y1])
for i in range(len(massiv)):
    print(massiv[i][0],massiv[i][1])