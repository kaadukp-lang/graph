import sys

MOD = 998244353


def mod_pow(base, exp):
	result = 1
	base %= MOD
	while exp:
		if exp & 1:
			result = (result * base) % MOD
		base = (base * base) % MOD
		exp >>= 1
	return result


def main():
	data = list(map(int, sys.stdin.buffer.read().split()))
	if len(data) < 2:
		return

	n, m = data[0], data[1]
	if n > m:
		n, m = m, n

	fact = [1] * (n + 1)
	for i in range(1, n + 1):
		fact[i] = fact[i - 1] * i % MOD

	inv_fact = [1] * (n + 1)
	inv_fact[n] = mod_pow(fact[n], MOD - 2)
	for i in range(n, 0, -1):
		inv_fact[i - 1] = inv_fact[i] * i % MOD

	def comb(nn, rr):
		if rr < 0 or rr > nn:
			return 0
		return fact[nn] * inv_fact[rr] % MOD * inv_fact[nn - rr] % MOD

	answer = 0
	for isolated_left in range(n + 1):
		ways_choose = comb(n, isolated_left)
		active_left = n - isolated_left
		term = mod_pow((mod_pow(2, active_left) - 1) % MOD, m)
		if isolated_left & 1:
			answer -= ways_choose * term
		else:
			answer += ways_choose * term
		answer %= MOD

	print(answer % MOD)


if __name__ == "__main__":
	main()

