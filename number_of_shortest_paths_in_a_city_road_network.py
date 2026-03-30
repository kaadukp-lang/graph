import sys
import heapq

MOD = 10 ** 9 + 7


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, m = data[0], data[1]
	graph = [[] for _ in range(n)]
	index = 2
	for _ in range(m):
		if index + 2 >= len(data):
			break
		u, v, w = data[index], data[index + 1], data[index + 2]
		index += 3
		if 0 <= u < n and 0 <= v < n:
			graph[u].append((v, w))
			graph[v].append((u, w))

	inf = 10 ** 18
	dist = [inf] * n
	ways = [0] * n
	dist[0] = 0
	ways[0] = 1
	heap = [(0, 0)]

	while heap:
		cost, node = heapq.heappop(heap)
		if cost != dist[node]:
			continue
		for nei, weight in graph[node]:
			new_cost = cost + weight
			if new_cost < dist[nei]:
				dist[nei] = new_cost
				ways[nei] = ways[node]
				heapq.heappush(heap, (new_cost, nei))
			elif new_cost == dist[nei]:
				ways[nei] = (ways[nei] + ways[node]) % MOD

	print(ways[n - 1] % MOD)


if __name__ == "__main__":
	main()
