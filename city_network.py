import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 3:
		return

	n = data[0]
	m = data[1]
	inf = 10 ** 15
	dist = [[inf] * n for _ in range(n)]
	for i in range(n):
		dist[i][i] = 0

	index = 2
	for _ in range(m):
		if index + 2 >= len(data):
			break
		u, v, w = data[index], data[index + 1], data[index + 2]
		index += 3
		if 0 <= u < n and 0 <= v < n and w < dist[u][v]:
			dist[u][v] = w
			dist[v][u] = w

	threshold = data[index] if index < len(data) else 0

	for via in range(n):
		via_row = dist[via]
		for i in range(n):
			if dist[i][via] == inf:
				continue
			base = dist[i][via]
			row = dist[i]
			for j in range(n):
				new_cost = base + via_row[j]
				if new_cost < row[j]:
					row[j] = new_cost

	best_city = -1
	best_count = 10 ** 9
	for city in range(n):
		count = 0
		for other in range(n):
			if other != city and dist[city][other] <= threshold:
				count += 1
		if count <= best_count:
			best_count = count
			best_city = city

	print(best_city)


if __name__ == "__main__":
	main()
