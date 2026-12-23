a = int(input())
b = int(input())

c = list(map(int, input().split()))
d = list(map(int, input().split()))

c.sort()
d.sort()

count = 0

if a == 1:
    for i in range(b):
        count += max(c[i], d[i])
else:
    d.reverse()
    for i in range(b):
        count += max(c[i], d[i])

print(count)