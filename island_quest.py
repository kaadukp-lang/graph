# 15.3.5 Island Quest - count number of islands
from collections import deque

n = int(input())
m = int(input())
grid = []
for _ in range(n):
    grid.append(list(map(int, input().split())))

visited = [[False] * m for _ in range(n)]


def bfs(r, c):
    queue = deque([(r, c)])
    visited[r][c] = True
    while queue:
        x, y = queue.popleft()
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and not visited[nx][ny] and grid[nx][ny] == 1:
                visited[nx][ny] = True
                queue.append((nx, ny))


islands = 0
for i in range(n):
    for j in range(m):
        if grid[i][j] == 1 and not visited[i][j]:
            bfs(i, j)
            islands += 1

print(islands)
