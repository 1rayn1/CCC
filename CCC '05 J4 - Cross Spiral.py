w, h, cw, ch, s = (int(input()) for _ in range(5))
room = [[0] * w for _ in range(h)]
for i in range(ch):
    for j in range(cw):
        room[i][j] = room[i][w - j - 1] = room[h - i - 1][j] = room[h - i - 1][w - j - 1] = 1
x, y = 0, cw
room[x][y] = 1
lm = [(0, -1), (-1, 0), (0, 1), (1, 0)]
rm = [(0, 1), (1, 0), (0, -1), (-1, 0)]
while s > 0:
    moves = lm if y < w // 2 else rm
    for dx, dy in moves:
        nx, ny = x + dx, y + dy
        if 0 <= nx < h and 0 <= ny < w and not room[nx][ny]:
            x, y = nx, ny
            room[x][y] = 1
            s -= 1
            break
    else:
        break
print(y + 1)
print(x + 1)