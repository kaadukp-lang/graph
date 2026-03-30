import sys


class UnionFind:
	def __init__(self, n):
		self.parent = list(range(n))
		self.size = [1] * n

	def find(self, x):
		while self.parent[x] != x:
			self.parent[x] = self.parent[self.parent[x]]
			x = self.parent[x]
		return x

	def union(self, a, b):
		root_a = self.find(a)
		root_b = self.find(b)
		if root_a == root_b:
			return
		if self.size[root_a] < self.size[root_b]:
			root_a, root_b = root_b, root_a
		self.parent[root_b] = root_a
		self.size[root_a] += self.size[root_b]


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, p = data[0], data[1]
	uf = UnionFind(n)
	index = 2
	for _ in range(p):
		if index + 1 >= len(data):
			break
		u, v = data[index], data[index + 1]
		index += 2
		if 0 <= u < n and 0 <= v < n:
			uf.union(u, v)

	component_sizes = {}
	for node in range(n):
		root = uf.find(node)
		component_sizes[root] = component_sizes.get(root, 0) + 1

	remaining = n
	answer = 0
	for size in component_sizes.values():
		remaining -= size
		answer += size * remaining

	print(answer)


if __name__ == "__main__":
	main()
