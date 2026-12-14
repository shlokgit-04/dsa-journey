"""Day 58 randomized tests (seeds 581-583), readable implementations."""
import random
import unittest

from day58.lc1_two_sum import two_sum
from day58.lc35_search_insert import search_insert
from day58.lc88_merge_sorted import merge


class Day58(unittest.TestCase):
    def test_two_sum(self):
        random.seed(581)
        for _ in range(500):
            a = [random.randint(-10**9, 10**9) for _ in range(random.randint(2, 200))]
            i = random.randrange(len(a))
            t = a[i] + a[random.choice([j for j in range(len(a)) if j != i])]
            got = two_sum(a, t)
            self.assertEqual(a[got[0]] + a[got[1]], t)
            self.assertEqual(got[0], min(got))
            self.assertEqual(len(set(got)), 2)

    def test_search_insert(self):
        random.seed(582)
        for _ in range(500):
            a = sorted(random.sample(range(-100, 100), random.randint(1, 30)))
            t = random.randint(-101, 101)
            want = next((k for k, v in enumerate(a) if v >= t), len(a))
            self.assertEqual(search_insert(a, t), want)

    def test_merge(self):
        random.seed(583)
        for _ in range(500):
            m, n = random.randint(0, 30), random.randint(0, 30)
            a1 = sorted(random.randint(-50, 50) for _ in range(m)) + [0] * n
            a2 = sorted(random.randint(-50, 50) for _ in range(n))
            want = sorted(a1[:m] + a2)
            merge(a1, m, a2, n)
            self.assertEqual(a1, want)


if __name__ == "__main__":
    unittest.main()
