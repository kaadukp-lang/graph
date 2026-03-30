import sys


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	index = 0
	n = data[index]
	index += 1
	t = data[index]
	index += 1

	reach = [[False] * n for _ in range(n)]
	for _ in range(t):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if 0 <= u < n and 0 <= v < n:
			reach[u][v] = True

	for via in range(n):
		reach_via = reach[via]
		for start in range(n):
			if not reach[start][via]:
				continue
			row = reach[start]
			for end in range(n):
				if reach_via[end]:
					row[end] = True

	q = data[index] if index < len(data) else 0
	index += 1
	answer = []
	for _ in range(q):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		answer.append("1" if 0 <= u < n and 0 <= v < n and reach[u][v] else "0")

	print(" ".join(answer))


if __name__ == "__main__":
	main()
