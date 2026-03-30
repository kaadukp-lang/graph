from collections import deque

def bfs(start, graph, visited):
    queue = deque()
    queue.append(start)
    visited[start] = True
    while queue:
        vertex = queue.popleft()
        print(vertex, end=" ")
        p = graph[vertex]
        while p is not None:
            neighbor = p[0]
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)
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
        bfs(i, graph, visited)
print()
