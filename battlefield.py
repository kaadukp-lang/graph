# 15.3.9 Battlefield - shortest safe route from first to last column
from collections import deque

R, C = map(int, input().split())
grid = []
for _ in range(R):
    grid.append(list(map(int, input().split())))

# Mark landmines and all their 4-adjacent cells as unsafe
unsafe = [[False] * C for _ in range(R)]
for i in range(R):
    for j in range(C):
        if grid[i][j] == 0:
            unsafe[i][j] = True
            for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                ni, nj = i + di, j + dj
                if 0 <= ni < R and 0 <= nj < C:
                    unsafe[ni][nj] = True

# BFS from all safe cells in the first column
dist = [[-1] * C for _ in range(R)]
queue = deque()
for i in range(R):
    if not unsafe[i][0]:
        dist[i][0] = 0
        queue.append((i, 0))

while queue:
    x, y = queue.popleft()
    for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nx, ny = x + dx, y + dy
        if 0 <= nx < R and 0 <= ny < C and not unsafe[nx][ny] and dist[nx][ny] == -1:
            dist[nx][ny] = dist[x][y] + 1
            queue.append((nx, ny))

ans = -1
for i in range(R):
    if dist[i][C - 1] != -1:
        if ans == -1 or dist[i][C - 1] < ans:
            ans = dist[i][C - 1]

print(ans)
