import sys

sys.setrecursionlimit(1_000_000)


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	n = data[0]
	graph = [[] for _ in range(n)]
	index = 1
	for _ in range(n - 1):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if 0 <= u < n and 0 <= v < n:
			graph[u].append(v)
			graph[v].append(u)

	inf = 10 ** 9
	answer = [inf] * (n + 1)

	def dfs(node, parent):
		dp = [inf, 0]
		size = 1
		for nei in graph[node]:
			if nei == parent:
				continue
			child_dp, child_size = dfs(nei, node)
			new_dp = [inf] * (size + child_size + 1)

			for kept in range(1, size + 1):
				if dp[kept] >= inf:
					continue
				new_dp[kept] = min(new_dp[kept], dp[kept] + 1)
				for take in range(1, child_size + 1):
					if child_dp[take] >= inf:
						continue
					new_dp[kept + take] = min(new_dp[kept + take], dp[kept] + child_dp[take])

			size += child_size
			dp = new_dp

		for comp_size in range(1, size + 1):
			extra = 0 if parent == -1 else 1
			answer[comp_size] = min(answer[comp_size], dp[comp_size] + extra)

		return dp, size

	dfs(0, -1)
	print(" ".join(str(answer[size]) for size in range(1, n + 1)))


if __name__ == "__main__":
	main()
