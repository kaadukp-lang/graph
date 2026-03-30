import sys


class UnionFind:
	def __init__(self, n):
		self.parent = list(range(n))
		self.rank = [0] * n

	def find(self, x):
		while self.parent[x] != x:
			self.parent[x] = self.parent[self.parent[x]]
			x = self.parent[x]
		return x

	def union(self, a, b):
		root_a = self.find(a)
		root_b = self.find(b)
		if root_a == root_b:
			return False
		if self.rank[root_a] < self.rank[root_b]:
			root_a, root_b = root_b, root_a
		self.parent[root_b] = root_a
		if self.rank[root_a] == self.rank[root_b]:
			self.rank[root_a] += 1
		return True


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return
	n, e = data[0], data[1]
	uf = UnionFind(n)
	index = 2
	has_cycle = 0

	for _ in range(e):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if not (0 <= u < n and 0 <= v < n):
			continue
		if not uf.union(u, v):
			has_cycle = 1
			break

	print(has_cycle)


if __name__ == "__main__":
	main()
