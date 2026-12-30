'''
Created on 2017. 7. 26.

Largest prime factor
Problem 3
The prime factors of 13195 are 5, 7, 13 and 29.

What is the largest prime factor of the number 600851475143 ?

Answer 6857

@author: sharb
'''


def solve(number=600851475143):
    if number < 2:
        raise ValueError("number must be >= 2")

    largest = 1
    while number % 2 == 0:
        largest = 2
        number //= 2

    factor = 3
    while factor * factor <= number:
        while number % factor == 0:
            largest = factor
            number //= factor
        factor += 2

    if number > 1:
        largest = number
    return largest


if __name__ == "__main__":
    print(solve())
