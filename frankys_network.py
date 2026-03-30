import sys
import heapq


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	edge_count = data[0]
	index = 1
	edges = []
	for _ in range(edge_count):
		if index + 2 >= len(data):
			break
		u, v, w = data[index], data[index + 1], data[index + 2]
		edges.append((u, v, w))
		index += 3

	if index + 1 >= len(data):
		return
	n = data[index]
	start = data[index + 1]

	graph = [[] for _ in range(n + 1)]
	for u, v, w in edges:
		if 1 <= u <= n and 1 <= v <= n:
			graph[u].append((v, w))

	inf = 10 ** 18
	dist = [inf] * (n + 1)
	dist[start] = 0
	heap = [(0, start)]

	while heap:
		cost, node = heapq.heappop(heap)
		if cost != dist[node]:
			continue
		for nei, weight in graph[node]:
			new_cost = cost + weight
			if new_cost < dist[nei]:
				dist[nei] = new_cost
				heapq.heappush(heap, (new_cost, nei))

	answer = max(dist[1:])
	print(-1 if answer >= inf else answer)


if __name__ == "__main__":
	main()
