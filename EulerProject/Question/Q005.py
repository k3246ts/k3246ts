'''
Created on 2017. 8. 16.

Smallest multiple
Problem 5
2520 is the smallest number that can be divided by each of the numbers from 1 to 10 without any remainder.

What is the smallest positive number that is evenly divisible by all of the numbers from 1 to 20?

Answer 232792560

@author: sharb
'''

import sys
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from EulerProject.Common.math_utils import lcm


def solve(limit=20):
    result = 1
    for i in range(2, limit + 1):
        result = lcm(result, i)
    return result


if __name__ == "__main__":
    print(solve())
