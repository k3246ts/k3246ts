'''
Created on 2018. 1. 3.

Special Pythagorean triplet
Problem 9
A Pythagorean triplet is a set of three natural numbers, a < b < c, for which,

a**2 + b**2 = c**2
For example, 3**2 + 4**2 = 9 + 16 = 25 = 5**2.

There exists exactly one Pythagorean triplet for which a + b + c = 1000.
Find the product abc.

Answer 31875000
@author: sharb
'''


def solve(perimeter=1000):
    for a in range(1, perimeter // 3):
        for b in range(a + 1, (perimeter - a) // 2 + 1):
            c = perimeter - a - b
            if b < c and a * a + b * b == c * c:
                return a * b * c
    raise ValueError(f"No Pythagorean triplet found for perimeter {perimeter}")


if __name__ == "__main__":
    print(solve())
