import sys
import heapq


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 3:
		return

	index = 0
	n, m, s = data[index], data[index + 1], data[index + 2]
	index += 3
	values = [0] + data[index:index + n]
	index += n

	graph = [[] for _ in range(n + 1)]
	for _ in range(m):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if 1 <= u <= n and 1 <= v <= n:
			graph[u].append(v)

	inf = 999999999
	dist = [inf] * (n + 1)
	if 1 <= s <= n:
		dist[s] = values[s]
		heap = [(dist[s], s)]
	else:
		heap = []

	while heap:
		cost, node = heapq.heappop(heap)
		if cost != dist[node]:
			continue
		for nei in graph[node]:
			new_cost = max(cost, values[nei])
			if new_cost < dist[nei]:
				dist[nei] = new_cost
				heapq.heappush(heap, (new_cost, nei))

	print(" ".join(str(dist[i]) for i in range(1, n + 1)) + " ")


if __name__ == "__main__":
	main()
