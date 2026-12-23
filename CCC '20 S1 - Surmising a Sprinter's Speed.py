import sys

input = sys.stdin.readline

a = input()

o = []

for _ in range(int(a)):
    b,c = input().split()
    o.append((int(b),int(c)))

o.sort()
speed = 0
for i in range(1,int(a)):
    dt = abs(o[i][0] - o[i-1][0])
    dd = abs(o[i][1] - o[i-1][1])
    speed = max(speed, dd/dt)

print(speed)