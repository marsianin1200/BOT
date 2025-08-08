from typing import List


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return abs(a)


def lcm(a: int, b: int) -> int:
    g = gcd(a, b)
    return abs(a // g * b) if g else 0


def sieve_primes(n: int) -> List[int]:
    if n < 2:
        return []
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    p = 2
    while p * p <= n:
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
        p += 1
    return [i for i, prime in enumerate(is_prime) if prime]


def fast_power(base: int, exp: int, mod: int | None = None) -> int:
    result = 1
    b = base % mod if mod else base
    e = exp
    while e > 0:
        if e & 1:
            result = (result * b) % mod if mod else (result * b)
        b = (b * b) % mod if mod else (b * b)
        e >>= 1
    return result