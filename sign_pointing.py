# 15.3.2 Sign Pointing - min cost 0-1 BFS
from collections import deque

M, N = map(int, input().split())
board = []
for _ in range(M):
    board.append(list(map(int, input().split())))

# direction encoded: 1=right, 2=left, 3=down, 4=up
dir_map = {1: (0, 1), 2: (0, -1), 3: (1, 0), 4: (-1, 0)}
all_dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]

dist = [[float('inf')] * N for _ in range(M)]
dist[0][0] = 0
dq = deque([(0, 0, 0)])  # (cost, row, col)

while dq:
    cost, r, c = dq.popleft()
    if cost > dist[r][c]:
        continue
    for dr, dc in all_dirs:
        nr, nc = r + dr, c + dc
        if 0 <= nr < M and 0 <= nc < N:
            move_cost = 0 if (dr, dc) == dir_map[board[r][c]] else 1
            new_cost = cost + move_cost
            if new_cost < dist[nr][nc]:
                dist[nr][nc] = new_cost
                if move_cost == 0:
                    dq.appendleft((new_cost, nr, nc))
                else:
                    dq.append((new_cost, nr, nc))

print(dist[M - 1][N - 1])
