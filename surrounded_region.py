# 15.3.8 Surrounded Region - flip all O's surrounded by X's
from collections import deque

M, N = map(int, input().split())
mat = []
for _ in range(M):
    row = input().split()
    if len(row) == 1:
        mat.append(list(row[0]))
    else:
        mat.append(row)


def bfs(r, c):
    queue = deque([(r, c)])
    mat[r][c] = 'S'
    while queue:
        x, y = queue.popleft()
        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < M and 0 <= ny < N and mat[nx][ny] == 'O':
                mat[nx][ny] = 'S'
                queue.append((nx, ny))


# Mark all border-connected O's as safe
for i in range(M):
    if mat[i][0] == 'O':
        bfs(i, 0)
    if mat[i][N - 1] == 'O':
        bfs(i, N - 1)
for j in range(N):
    if mat[0][j] == 'O':
        bfs(0, j)
    if mat[M - 1][j] == 'O':
        bfs(M - 1, j)

# Flip: remaining O -> X, S -> O
for i in range(M):
    for j in range(N):
        if mat[i][j] == 'O':
            mat[i][j] = 'X'
        elif mat[i][j] == 'S':
            mat[i][j] = 'O'

for row in mat:
    print(''.join(row))
