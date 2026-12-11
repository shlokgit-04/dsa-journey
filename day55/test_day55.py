"""Day 55 randomized + edge tests: LC 206, 136, 53 (verifies against brute force)."""
import random
import sys
import unittest

sys.path.insert(0, "/workspace/dsa-journey")

from day55.lc206_reverse_list import (
    ListNode,
    from_pylist,
    reverse_list,
    to_pylist,
)
from day55.lc136_single_number import single_number
from day55.lc53_max_subarray import max_subarray


def brute_max_subarray(nums):
    best = None
    for i in range(len(nums)):
        s = 0
        for j in range(i, len(nums)):
            s += nums[j]
            best = s if best is None or s > best else best
    return best


class TestDay55(unittest.TestCase):
    def test_lc206_examples(self):
        self.assertEqual(to_pylist(reverse_list(from_pylist([1, 2, 3, 4, 5]))), [5, 4, 3, 2, 1])
        self.assertEqual(to_pylist(reverse_list(from_pylist([1, 2]))), [2, 1])
        self.assertEqual(to_pylist(reverse_list(None)), [])
        self.assertEqual(to_pylist(reverse_list(from_pylist([0]))), [0])

    def test_lc206_random(self):
        for _ in range(200):
            vals = [random.randint(-100, 100) for _ in range(random.randint(0, 40))]
            self.assertEqual(to_pylist(reverse_list(from_pylist(vals))), vals[::-1])

    def test_lc136_examples(self):
        self.assertEqual(single_number([2, 2, 1]), 1)
        self.assertEqual(single_number([4, 1, 2, 1, 2]), 4)
        self.assertEqual(single_number([1]), 1)

    def test_lc136_random(self):
        for _ in range(200):
            uniq = [random.randint(-100, 100) for _ in range(random.randint(1, 15))]
            nums = uniq * 2 + [random.randint(101, 1000)]
            random.shuffle(nums)
            self.assertEqual(single_number(nums), [x for x in nums if nums.count(x) == 1][0])

    def test_lc53_examples(self):
        self.assertEqual(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), 6)
        self.assertEqual(max_subarray([1]), 1)
        self.assertEqual(max_subarray([5, 4, -1, 7, 8]), 23)
        self.assertEqual(max_subarray([-1]), -1)

    def test_lc53_random(self):
        for _ in range(300):
            nums = [random.randint(-100, 100) for _ in range(random.randint(1, 40))]
            self.assertEqual(max_subarray(nums), brute_max_subarray(nums))


if __name__ == "__main__":
    unittest.main()
