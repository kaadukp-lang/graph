import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, m = data[0], data[1]
	graph = [[] for _ in range(n)]
	index = 2
	for _ in range(m):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		u -= 1
		v -= 1
		if 0 <= u < n and 0 <= v < n:
			graph[u].append(v)
			graph[v].append(u)

	flowers = [0] * n
	for garden in range(n):
		used = [False] * 5
		for nei in graph[garden]:
			if flowers[nei] != 0:
				used[flowers[nei]] = True
		for flower in range(1, 5):
			if not used[flower]:
				flowers[garden] = flower
				break

	print(" ".join(map(str, flowers)))


if __name__ == "__main__":
	main()
