'''
Created on 2018. 1. 3.

10001st prime
Problem 7
By listing the first six prime numbers: 2, 3, 5, 7, 11, and 13, we can see that the 6th prime is 13.

What is the 10 001st prime number?

Answer 104743

@author: sharb
'''

import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from EulerProject.Common.math_utils import is_prime


def solve(nth=10001):
    if nth < 1:
        raise ValueError("nth must be >= 1")
    if nth == 1:
        return 2

    count = 1
    candidate = 1
    while count < nth:
        candidate += 2
        if is_prime(candidate):
            count += 1
    return candidate


if __name__ == "__main__":
    print(solve())
