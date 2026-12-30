'''
Created on 2018. 1. 10.

Power digit sum
Problem 16
2^15 = 32768 and the sum of its digits is 3 + 2 + 7 + 6 + 8 = 26.

What is the sum of the digits of the number 2^1000?

Answer 1366
@author: sharb
'''


def solve(exponent=1000):
    return sum(int(digit) for digit in str(2**exponent))


if __name__ == "__main__":
    print(solve())
