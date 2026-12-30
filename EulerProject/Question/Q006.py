'''
Created on 2017. 8. 16.

Sum square difference
Problem 6
The sum of the squares of the first ten natural numbers is,

1**2 + 2**2 + ... + 10**2 = 385
The square of the sum of the first ten natural numbers is,

(1 + 2 + ... + 10)**2 = 55**2 = 3025
Hence the difference between the sum of the squares of the first ten natural numbers and the square of the sum is 3025 - 385 = 2640.

Find the difference between the sum of the squares of the first one hundred natural numbers and the square of the sum.

Answer 25164150

http://mathbang.net/628

@author: sharb
'''


def solve(limit=100):
    sum_of_n = limit * (limit + 1) // 2
    sum_of_squares = limit * (limit + 1) * (2 * limit + 1) // 6
    return sum_of_n**2 - sum_of_squares


if __name__ == "__main__":
    print(solve())
