import sys
import heapq

MOD = 10 ** 9 + 7


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, m = data[0], data[1]
	graph = [[] for _ in range(n + 1)]
	index = 2
	for _ in range(m):
		if index + 2 >= len(data):
			break
		u, v, w = data[index], data[index + 1], data[index + 2]
		index += 3
		if 1 <= u <= n and 1 <= v <= n:
			graph[u].append((v, w))
			graph[v].append((u, w))

	inf = 10 ** 18
	dist = [inf] * (n + 1)
	dist[n] = 0
	heap = [(0, n)]

	while heap:
		cost, node = heapq.heappop(heap)
		if cost != dist[node]:
			continue
		for nei, weight in graph[node]:
			new_cost = cost + weight
			if new_cost < dist[nei]:
				dist[nei] = new_cost
				heapq.heappush(heap, (new_cost, nei))

	order = sorted(range(1, n + 1), key=lambda node: dist[node])
	dp = [0] * (n + 1)
	dp[n] = 1

	for node in order:
		for nei, _ in graph[node]:
			if dist[nei] < dist[node]:
				dp[node] = (dp[node] + dp[nei]) % MOD

	print(dp[1])


if __name__ == "__main__":
	main()
