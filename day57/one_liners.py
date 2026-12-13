"""Day 57 one-liner variants (the compact forms submitted on LeetCode)."""
from functools import reduce
from collections import Counter

ROMAN = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}


class OneLiners:
    reverseString = lambda self, s: s.reverse()

    romanToInt = lambda self, s: sum(ROMAN[c] for c in s) - 2 * sum(
        ROMAN[a] for a, b in zip(s, s[1:]) if ROMAN[a] < ROMAN[b])

    climbStairs = lambda self, n: reduce(
        lambda p, _: (p[1], p[0] + p[1]), range(n - 1), (1, 1))[1]

    majorityElement = lambda self, nums: Counter(nums).most_common(1)[0][0]

    removeDuplicates = lambda self, nums: (
        nums.__setitem__(slice(None), sorted(set(nums))), len(set(nums)))[1]
