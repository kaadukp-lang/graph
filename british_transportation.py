import sys


def solve_case(n, buses):
	inf = 10 ** 30
	dp = [inf] * (n + 1)
	dp[1] = 0

	for left, right, cost in buses:
		if left > right:
			left, right = right, left
		if not (1 <= left <= n and 1 <= right <= n):
			continue
		current_best = inf
		for city in range(left + 1, right + 1):
			current_best = min(current_best, dp[city - 1])
			if current_best + cost < dp[city]:
				dp[city] = current_best + cost

	return -1 if dp[n] >= inf else dp[n]


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if not data:
		return

	index = 0
	test_cases = data[index]
	index += 1
	answers = []

	for _ in range(test_cases):
		if index + 1 >= len(data):
			break
		n, m = data[index], data[index + 1]
		index += 2
		buses = []
		for _ in range(m):
			if index + 2 >= len(data):
				break
			buses.append((data[index], data[index + 1], data[index + 2]))
			index += 3
		buses.sort(key=lambda item: (item[1], item[0]))
		answers.append(str(solve_case(n, buses)))

	print("\n".join(answers))


if __name__ == "__main__":
	main()
