import sys
import heapq


def dijkstra(grid, initial):
	n = len(grid)
	inf = 10 ** 30
	dist = [[inf] * n for _ in range(n)]
	heap = []

	for row, col, cost in initial:
		if cost < dist[row][col]:
			dist[row][col] = cost
			heapq.heappush(heap, (cost, row, col))

	while heap:
		cost, row, col = heapq.heappop(heap)
		if cost != dist[row][col]:
			continue
		if row > 0:
			new_cost = cost + grid[row - 1][col]
			if new_cost < dist[row - 1][col]:
				dist[row - 1][col] = new_cost
				heapq.heappush(heap, (new_cost, row - 1, col))
		if row + 1 < n:
			new_cost = cost + grid[row + 1][col]
			if new_cost < dist[row + 1][col]:
				dist[row + 1][col] = new_cost
				heapq.heappush(heap, (new_cost, row + 1, col))
		if col > 0:
			new_cost = cost + grid[row][col - 1]
			if new_cost < dist[row][col - 1]:
				dist[row][col - 1] = new_cost
				heapq.heappush(heap, (new_cost, row, col - 1))
		if col + 1 < n:
			new_cost = cost + grid[row][col + 1]
			if new_cost < dist[row][col + 1]:
				dist[row][col + 1] = new_cost
				heapq.heappush(heap, (new_cost, row, col + 1))

	return dist


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, limit = data[0], data[1]
	values = data[2:2 + n * n]
	grid = [values[i * n:(i + 1) * n] for i in range(n)]

	root_dist = dijkstra(grid, [(0, 0, 0)])
	best = 1

	for target_row in range(n):
		initial = [(target_row, col, root_dist[target_row][col]) for col in range(n)]
		row_dist = dijkstra(grid, initial)
		for target_col in range(n):
			min_cost = min(row_dist[row][target_col] for row in range(n))
			if min_cost <= limit:
				best = max(best, (target_row + 1) * (target_col + 1))

	print(best)


if __name__ == "__main__":
	main()
