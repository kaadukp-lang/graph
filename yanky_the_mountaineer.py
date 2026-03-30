import sys
import heapq


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	rows, cols = data[0], data[1]
	values = data[2:2 + rows * cols]
	grid = [values[i * cols:(i + 1) * cols] for i in range(rows)]

	inf = 10 ** 18
	dist = [[inf] * cols for _ in range(rows)]
	dist[0][0] = 0
	heap = [(0, 0, 0)]

	while heap:
		effort, row, col = heapq.heappop(heap)
		if effort != dist[row][col]:
			continue
		if row == rows - 1 and col == cols - 1:
			print(effort)
			return
		current = grid[row][col]
		for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
			nr, nc = row + dr, col + dc
			if 0 <= nr < rows and 0 <= nc < cols:
				new_effort = max(effort, abs(current - grid[nr][nc]))
				if new_effort < dist[nr][nc]:
					dist[nr][nc] = new_effort
					heapq.heappush(heap, (new_effort, nr, nc))

	print(0)


if __name__ == "__main__":
	main()
