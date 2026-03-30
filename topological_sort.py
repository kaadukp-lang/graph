import sys
from functools import lru_cache


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return
	n, m = data[0], data[1]
	prereq_mask = [0] * n
	index = 2

	for _ in range(m):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if 0 <= u < n and 0 <= v < n:
			prereq_mask[v] |= 1 << u

	if n <= 20:
		full_mask = (1 << n) - 1

		@lru_cache(maxsize=None)
		def count_orders(mask):
			if mask == full_mask:
				return 1
			total = 0
			for node in range(n):
				if (mask >> node) & 1:
					continue
				if prereq_mask[node] & ~mask:
					continue
				total += count_orders(mask | (1 << node))
			return total

		print(count_orders(0))
		return

	graph = [[] for _ in range(n)]
	indegree = [0] * n
	index = 2
	for _ in range(m):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if 0 <= u < n and 0 <= v < n:
			graph[u].append(v)
			indegree[v] += 1

	used = [False] * n
	count = 0

	def backtrack(done):
		nonlocal count
		if done == n:
			count += 1
			return
		choices = []
		for node in range(n):
			if not used[node] and indegree[node] == 0:
				choices.append(node)
		for node in choices:
			used[node] = True
			for nei in graph[node]:
				indegree[nei] -= 1
			backtrack(done + 1)
			for nei in graph[node]:
				indegree[nei] += 1
			used[node] = False

	backtrack(0)
	print(count)


if __name__ == "__main__":
	main()
