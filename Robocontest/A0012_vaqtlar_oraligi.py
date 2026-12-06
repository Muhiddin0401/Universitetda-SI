# A0012 — Vaqtlar oralig'i
# https://robocontest.uz/tasks/A0012

from datetime import time
so1,mi1,se1 = map(int,input().split())
so2,mi2,se2 = map(int,input().split())
t1 = so1 * 3600 + mi1 * 60 + se1
t2 = so2 * 3600 + mi2 * 60 + se2
print(t2-t1)
