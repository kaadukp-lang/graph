import sys
from collections import deque
sys.setrecursionlimit(100000)

def flood_fill(picture, r, c, new_color, orig_color):
    if r < 0 or r >= len(picture) or c < 0 or c >= len(picture[0]):
        return
    if picture[r][c] != orig_color:
        return
    picture[r][c] = new_color
    flood_fill(picture, r - 1, c, new_color, orig_color)
    flood_fill(picture, r + 1, c, new_color, orig_color)
    flood_fill(picture, r, c - 1, new_color, orig_color)
    flood_fill(picture, r, c + 1, new_color, orig_color)

M, N = map(int, input().split())
picture = []
for _ in range(M):
    picture.append(list(map(int, input().split())))

r, c, color = map(int, input().split())

orig_color = picture[r][c]
if orig_color != color:
    flood_fill(picture, r, c, color, orig_color)

for row in picture:
    print(' '.join(map(str, row)) + ' ')
