'''
Created on 2018. 1. 10.

Number letter counts
Problem 17
If the numbers 1 to 5 are written out in words: one, two, three, four, five, then there are 3 + 3 + 5 + 4 + 4 = 19 letters used in total.

If all the numbers from 1 to 1000 (one thousand) inclusive were written out in words, how many letters would be used?

NOTE: Do not count spaces or hyphens. For example, 342 (three hundred and forty-two) contains 23 letters and 115 (one hundred and fifteen) contains 20 letters. The use of "and" when writing out numbers is in compliance with British usage.

Answer 21124

@author: sharb
'''

ONES = (
    "",
    "one",
    "two",
    "three",
    "four",
    "five",
    "six",
    "seven",
    "eight",
    "nine",
    "ten",
    "eleven",
    "twelve",
    "thirteen",
    "fourteen",
    "fifteen",
    "sixteen",
    "seventeen",
    "eighteen",
    "nineteen",
)
TENS = (
    "",
    "",
    "twenty",
    "thirty",
    "forty",
    "fifty",
    "sixty",
    "seventy",
    "eighty",
    "ninety",
)


def number_to_words(n):
    if not 1 <= n <= 1000:
        raise ValueError("n must be between 1 and 1000")
    if n == 1000:
        return "onethousand"
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + ONES[n % 10]
    hundreds = ONES[n // 100] + "hundred"
    remainder = n % 100
    if remainder == 0:
        return hundreds
    return hundreds + "and" + number_to_words(remainder)


def solve(limit=1000):
    return sum(len(number_to_words(n)) for n in range(1, limit + 1))


if __name__ == "__main__":
    print(solve())
