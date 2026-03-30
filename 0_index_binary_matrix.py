# 15.3.3 Write the code - disconnect binary matrix by flipping at most one cell
M, N = map(int, input().split())
mat = []
for _ in range(M):
    mat.append(list(map(int, input().split())))

if mat[0][0] == 0 or mat[M - 1][N - 1] == 0:
    print(1)
else:
    # Count paths from (0,0) to (i,j) going right/down through 1s
    up = [[0] * N for _ in range(M)]
    up[0][0] = 1
    for i in range(M):
        for j in range(N):
            if i == 0 and j == 0:
                continue
            if mat[i][j] == 0:
                continue
            if i > 0:
                up[i][j] += up[i - 1][j]
            if j > 0:
                up[i][j] += up[i][j - 1]
    total = up[M - 1][N - 1]

    if total == 0:
        print(1)
    else:
        # Count paths from (i,j) to (M-1,N-1)
        down = [[0] * N for _ in range(M)]
        down[M - 1][N - 1] = 1
        for i in range(M - 1, -1, -1):
            for j in range(N - 1, -1, -1):
                if i == M - 1 and j == N - 1:
                    continue
                if mat[i][j] == 0:
                    continue
                if i < M - 1:
                    down[i][j] += down[i + 1][j]
                if j < N - 1:
                    down[i][j] += down[i][j + 1]

        found = False
        for i in range(M):
            for j in range(N):
                if (i == 0 and j == 0) or (i == M - 1 and j == N - 1):
                    continue
                if mat[i][j] == 1 and up[i][j] * down[i][j] == total:
                    found = True
                    break
            if found:
                break

        print(1 if found else 0)
