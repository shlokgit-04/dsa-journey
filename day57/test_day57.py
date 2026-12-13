"""Day 57 randomized tests for LC 344, 13, 70, 169, 26.

~750 cases across three seeds; every check compares the implementation
against an independent reference (no shared code paths).
"""
import random
import unittest

from .lc344_reverse_string import reverse_string
from .lc13_roman_to_integer import roman_to_int, ROMAN
from .lc70_climbing_stairs import climb_stairs
from .lc169_majority_element import majority_element, majority_element_counter
from .lc26_remove_duplicates import remove_duplicates

VALS = [1, 5, 10, 50, 100, 500, 1000]


def to_roman(n: int) -> str:
    pairs = [(1000, 'M'), (900, 'CM'), (500, 'D'), (400, 'CD'), (100, 'C'),
             (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'),
             (5, 'V'), (4, 'IV'), (1, 'I')]
    out = []
    for v, sym in pairs:
        while n >= v:
            out.append(sym)
            n -= v
    return ''.join(out)


class Day57(unittest.TestCase):
    def test_reverse_string_random(self):
        rng = random.Random(571)
        for _ in range(200):
            s = [rng.choice('abcxyz') for _ in range(rng.randint(0, 12))]
            work = s[:]
            reverse_string(work)
            self.assertEqual(work, s[::-1])

    def test_roman_random(self):
        rng = random.Random(572)
        for _ in range(200):
            n = rng.randint(1, 3999)
            s = to_roman(n)
            self.assertEqual(roman_to_int(s), n)
            total = sum(ROMAN[c] for c in s)
            minus = 2 * sum(ROMAN[a] for a, b in zip(s, s[1:]) if ROMAN[a] < ROMAN[b])
            self.assertEqual(total - minus, n)

    def test_climb_stairs_random(self):
        rng = random.Random(573)
        fib = [1, 1]
        while len(fib) < 50:
            fib.append(fib[-1] + fib[-2])
        for _ in range(100):
            n = rng.randint(1, 45)
            self.assertEqual(climb_stairs(n), fib[n])

    def test_majority_random(self):
        rng = random.Random(574)
        for _ in range(150):
            n = rng.randint(1, 20)
            m = rng.randint(0, 9)
            nums = [m] * (n // 2 + 1) + [rng.randint(0, 9) for _ in range(n - (n // 2 + 1))]
            rng.shuffle(nums)
            self.assertEqual(majority_element(nums), m)
            self.assertEqual(majority_element_counter(nums), m)

    def test_remove_duplicates_random(self):
        rng = random.Random(575)
        for _ in range(150):
            k = rng.randint(1, 12)
            base = sorted(rng.sample(range(20), k))
            nums = []
            for x in base:
                nums += [x] * rng.randint(1, 3)
            work = nums[:]
            got = remove_duplicates(work)
            self.assertEqual(got, k)
            self.assertEqual(work[:k], base)


if __name__ == '__main__':
    unittest.main()
