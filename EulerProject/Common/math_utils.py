"""Shared number theory and math helpers for Project Euler solutions."""

import math


def is_prime(n):
    """Return True if n is a prime number."""
    if n <= 1:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    limit = math.isqrt(n)
    factor = 5
    while factor <= limit:
        if n % factor == 0 or n % (factor + 2) == 0:
            return False
        factor += 6
    return True


def primes_below(limit):
    """Return a list of all primes strictly less than limit using Sieve of Eratosthenes."""
    if limit <= 2:
        return []
    sieve = bytearray(b"\x01") * limit
    sieve[0] = sieve[1] = 0
    for p in range(2, math.isqrt(limit - 1) + 1):
        if sieve[p]:
            sieve[p * p : limit : p] = bytearray(len(range(p * p, limit, p)))
    return [i for i, flag in enumerate(sieve) if flag]


def lcm(a, b):
    """Return the least common multiple of a and b."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // math.gcd(a, b)


def divisors(n):
    """Return a sorted list of all positive divisors of n."""
    if n <= 0:
        raise ValueError("n must be positive")
    small = []
    large = []
    for d in range(1, math.isqrt(n) + 1):
        if n % d == 0:
            small.append(d)
            other = n // d
            if other != d:
                large.append(other)
    return small + large[::-1]


def divisor_count(n):
    """Return the number of positive divisors of n via prime factorization."""
    if n <= 0:
        raise ValueError("n must be positive")
    count = 1
    exp = 0
    while n % 2 == 0:
        n //= 2
        exp += 1
    if exp:
        count *= exp + 1

    factor = 3
    while factor * factor <= n:
        exp = 0
        while n % factor == 0:
            n //= factor
            exp += 1
        if exp:
            count *= exp + 1
        factor += 2

    if n > 1:
        count *= 2
    return count


def totient(n):
    """Return Euler's totient phi(n)."""
    if n <= 0:
        raise ValueError("n must be positive")
    res = n
    p = 2
    while p * p <= n:
        if n % p == 0:
            while n % p == 0:
                n //= p
            res -= res // p
        p += 1
    if n > 1:
        res -= res // n
    return res
