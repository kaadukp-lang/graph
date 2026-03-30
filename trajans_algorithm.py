import sys

sys.setrecursionlimit(1_000_000)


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

	disc = [-1] * n
	low = [0] * n
	parent = [-1] * n
	articulation = [False] * n
	timer = 0

	def dfs(node):
		nonlocal timer
		disc[node] = low[node] = timer
		timer += 1
		child_count = 0

		for nei in graph[node]:
			if disc[nei] == -1:
				parent[nei] = node
				child_count += 1
				dfs(nei)
				low[node] = min(low[node], low[nei])

				if parent[node] == -1 and child_count > 1:
					articulation[node] = True
				if parent[node] != -1 and low[nei] >= disc[node]:
					articulation[node] = True
			elif nei != parent[node]:
				low[node] = min(low[node], disc[nei])

	for node in range(n):
		if disc[node] == -1:
			dfs(node)

	result = [str(node) for node in range(n) if articulation[node]]
	print(" ".join(result) if result else "-1")


if __name__ == "__main__":
	main()
