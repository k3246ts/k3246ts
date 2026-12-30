'''
Created on 2017. 7. 26.

Largest palindrome product
Problem 4
A palindromic number reads the same both ways. The largest palindrome made from the product of two 2-digit numbers is 9009 = 91 × 99.

Find the largest palindrome made from the product of two 3-digit numbers.

Answer 906609

@author: sharb
'''


def is_palindrome(n):
    s = str(n)
    return s == s[::-1]


def solve(digits=3):
    lo = 10 ** (digits - 1)
    hi = 10**digits - 1
    best = 0
    for a in range(hi, lo - 1, -1):
        if a * a <= best:
            break
        for b in range(a, lo - 1, -1):
            prod = a * b
            if prod <= best:
                break
            if is_palindrome(prod):
                best = prod
    return best


if __name__ == "__main__":
    print(solve())
