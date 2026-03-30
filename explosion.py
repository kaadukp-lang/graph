# 15.3.10 Explosion - safe mixing check using Union-Find
class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n + 1))
        self.rank = [0] * (n + 1)

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1


n, m = map(int, input().split())
M_arr = [list(map(int, input().split())) for _ in range(n)]
D_arr = [list(map(int, input().split())) for _ in range(m)]

max_val = max(max(a, b) for a, b in M_arr + D_arr)
uf = UnionFind(max_val)

results = []
for x, y in M_arr:
    safe = True
    for p, q in D_arr:
        fp, fq = uf.find(p), uf.find(q)
        fx, fy = uf.find(x), uf.find(y)
        if (fp == fx and fq == fy) or (fp == fy and fq == fx):
            safe = False
            break
    if safe:
        uf.union(x, y)
        results.append('1')
    else:
        results.append('0')

print(' '.join(results))
