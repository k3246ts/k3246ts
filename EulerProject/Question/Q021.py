'''
Created on 2026. 12. 31.

Amicable Numbers
Problem 21
Let d(n) be defined as the sum of proper divisors of n (numbers less than n which divide evenly into n).
If d(a) = b and d(b) = a, where a != b, then a and b are an amicable pair and each of a and b are called amicable numbers.

For example, the proper divisors of 220 are 1, 2, 4, 5, 10, 11, 20, 22, 44, 55 and 110; therefore d(220) = 284. The proper divisors of 284 are 1, 2, 4, 71 and 142; so d(284) = 220.

Evaluate the sum of all the amicable numbers under 10000.

Answer 31626
'''

from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from EulerProject.Common.math_utils import divisors


def proper_divisor_sums(limit):
    """Return a list where entry n is the sum of proper divisors of n for 0 <= n < limit."""
    sums = [0] * limit
    for i in range(1, limit // 2 + 1):
        for j in range(2 * i, limit, i):
            sums[j] += i
    return sums


def solve(limit=10000):
    sums = proper_divisor_sums(limit)
    total = 0
    for a in range(2, limit):
        b = sums[a]
        if b == a or b <= 1:
            continue
        d_b = sums[b] if b < limit else sum(divisors(b)) - b
        if d_b == a:
            total += a
    return total


if __name__ == "__main__":
    print(solve())
