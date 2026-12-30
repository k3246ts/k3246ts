'''
Created on 2018. 1. 10.

Lattice paths
Problem 15
Starting in the top left corner of a 2x2 grid, and only being able to move to the right and down, there are exactly 6 routes to the bottom right corner.

How many such routes are there through a 20x20 grid?

Answer 137846528820
@author: sharb
'''

import math


def solve(rows=20, cols=20):
    return math.comb(rows + cols, rows)


if __name__ == "__main__":
    print(solve())
