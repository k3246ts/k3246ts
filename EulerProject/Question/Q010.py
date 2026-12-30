'''
Created on 2018. 1. 3.

Summation of primes
Problem 10
The sum of the primes below 10 is 2 + 3 + 5 + 7 = 17.

Find the sum of all the primes below two million.

Answer 142913828922
@author: sharb
'''

import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from EulerProject.Common.math_utils import primes_below


def solve(limit=2_000_000):
    return sum(primes_below(limit))


if __name__ == "__main__":
    print(solve())
