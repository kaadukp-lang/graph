import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	n = data[0]
	coords = []
	index = 1
	for _ in range(n):
		if index + 1 >= len(data):
			break
		coords.append((data[index], data[index + 1]))
		index += 2

	if n <= 1:
		print(0)
		return

	used = [False] * n
	min_cost = [10 ** 18] * n
	min_cost[0] = 0
	answer = 0

	for _ in range(n):
		node = -1
		for i in range(n):
			if not used[i] and (node == -1 or min_cost[i] < min_cost[node]):
				node = i
		used[node] = True
		answer += min_cost[node]

		x1, y1 = coords[node]
		for nei in range(n):
			if used[nei]:
				continue
			x2, y2 = coords[nei]
			weight = abs(x1 - x2) + abs(y1 - y2)
			if weight < min_cost[nei]:
				min_cost[nei] = weight

	print(answer)


if __name__ == "__main__":
	main()
