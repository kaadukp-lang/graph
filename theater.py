# 15.3.4 Theater - longest common subsequence of K permutations
N = int(input())
K = int(input())
perms = []
for _ in range(K):
    perms.append(list(map(int, input().split())))

# pos[k][x] = position of element x in permutation k
pos = [[0] * (N + 1) for _ in range(K)]
for k in range(K):
    for i, x in enumerate(perms[k]):
        pos[k][x] = i

# dp[x] = length of longest common subsequence ending at element x
# Iterate elements in order of perm[0]; x before y in perm[0] means we process y after x
dp = [1] * (N + 1)

for i in range(N):
    x = perms[0][i]
    for j in range(i):
        y = perms[0][j]
        # y must come before x in all permutations
        if all(pos[k][y] < pos[k][x] for k in range(1, K)):
            if dp[y] + 1 > dp[x]:
                dp[x] = dp[y] + 1

print(max(dp[1:N + 1]))
