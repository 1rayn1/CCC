a,b,c,d = map(int, input().split())

perim1 = 2 * ((a + c) + max(b, d))

perim2 = 2 * (max(a, c) + (b + d))

print(min(perim1, perim2))