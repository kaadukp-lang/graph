# 15.3.7 Between Primes - shortest path between two 4-digit primes changing one digit at a time
from collections import deque


def sieve(limit):
    is_prime = [True] * (limit + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if is_prime[i]:
            for j in range(i * i, limit + 1, i):
                is_prime[j] = False
    return is_prime


is_prime = sieve(9999)
primes_set = set(p for p in range(1000, 10000) if is_prime[p])

n1, n2 = map(int, input().split())

dist = {n1: 0}
queue = deque([n1])

while queue:
    curr = queue.popleft()
    if curr == n2:
        break
    curr_str = str(curr)
    for pos in range(4):
        for d in '0123456789':
            new_str = curr_str[:pos] + d + curr_str[pos + 1:]
            new_num = int(new_str)
            if new_num in primes_set and new_num not in dist:
                dist[new_num] = dist[curr] + 1
                queue.append(new_num)

print(dist.get(n2, -1))
