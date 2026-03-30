# 15.3.6 Possible Paths - count all paths from (0,0) to (n-1,n-1)
import sys
sys.setrecursionlimit(1000000)


def countPaths(n, grid):
    count = [0]

    def dfs(r, c):
        if r == n - 1 and c == n - 1:
            count[0] += 1
            return
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 1:
                grid[nr][nc] = 0
                dfs(nr, nc)
                grid[nr][nc] = 1

    if grid[0][0] == 0:
        return 0
    grid[0][0] = 0
    dfs(0, 0)
    return count[0]


n = int(input())
grid = []
for _ in range(n):
    grid.append(list(map(int, input().split())))

print(countPaths(n, grid))
