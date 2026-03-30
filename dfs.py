import sys
sys.setrecursionlimit(100000)

def dfs(i, graph, visited):
    print(i, end=" ")
    visited[i] = True
    p = graph[i]
    while p is not None:
        vertex = p[0]
        if not visited[vertex]:
            dfs(vertex, graph, visited)
        p = p[1]

n, m = map(int, input().split())
graph = [None] * (n + 1)

for _ in range(m):
    u, v = map(int, input().split())
    graph[u] = (v, graph[u])
    graph[v] = (u, graph[v])

visited = [False] * (n + 1)

for i in range(1, n + 1):
    if not visited[i]:
        dfs(i, graph, visited)
print()
