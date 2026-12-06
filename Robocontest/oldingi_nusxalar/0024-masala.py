s1, m1, c1 = map(int, input().split())
s2, m2, c2 = map(int, input().split())
print(s2 * 3600 + m2 * 60 + c2 - (s1 * 3600 + m1 * 60 + c1))
