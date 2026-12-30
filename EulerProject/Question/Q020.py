'''
Created on 2026. 12. 30.

Factorial Digit Sum
Problem 20
n! means n x (n - 1) x ... x 3 x 2 x 1.

For example, 10! = 10 x 9 x ... x 3 x 2 x 1 = 3628800,
and the sum of the digits in the number 10! is 3 + 6 + 2 + 8 + 8 + 0 + 0 = 27.

Find the sum of the digits in the number 100!.

Answer 648
'''

import math


def factorial_digit_sum(n):
    return sum(int(digit) for digit in str(math.factorial(n)))


def solve(n=100):
    return factorial_digit_sum(n)


if __name__ == "__main__":
    print(solve())
