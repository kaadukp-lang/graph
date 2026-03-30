import sys
from collections import deque


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return
	n, e = data[0], data[1]
	graph = [[] for _ in range(n)]
	index = 2
	for _ in range(e):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if 0 <= u < n and 0 <= v < n:
			graph[u].append(v)
			graph[v].append(u)

	color = [-1] * n
	for start in range(n):
		if color[start] != -1:
			continue
		queue = deque([start])
		color[start] = 0
		while queue:
			node = queue.popleft()
			for nei in graph[node]:
				if color[nei] == -1:
					color[nei] = color[node] ^ 1
					queue.append(nei)
				elif color[nei] == color[node]:
					print(0)
					return

	print(1)


if __name__ == "__main__":
	main()
