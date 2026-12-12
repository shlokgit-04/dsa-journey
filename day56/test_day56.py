"""Day 56 randomized tests (700+ cases across LC 125, 242, 283)."""
import random, unittest
from .lc125_valid_palindrome import valid_palindrome
from .lc242_valid_anagram import valid_anagram
from .lc283_move_zeroes import Solution as _S283

class Day56(unittest.TestCase):
    def test_palindrome_random(self):
        rng = random.Random(561)
        for _ in range(250):
            s = ''.join(rng.choice('aAbB 123,.;:!') for _ in range(rng.randint(0, 40)))
            cleaned = [c.lower() for c in s if c.isalnum()]
            self.assertEqual(valid_palindrome(s), cleaned == cleaned[::-1], repr(s))

    def test_anagram_random(self):
        rng = random.Random(562)
        for _ in range(250):
            s = ''.join(rng.choice('abcxyz') for _ in range(rng.randint(0, 30)))
            t = list(s); rng.shuffle(t)
            if rng.random() < 0.25 and t: t[rng.randrange(len(t))] = rng.choice('qwert')
            self.assertEqual(valid_anagram(s, ''.join(t)), sorted(s) == sorted(t))

    def test_move_zeroes_random(self):
        rng = random.Random(563)
        for _ in range(250):
            n = rng.randint(0, 25)
            nums = [rng.choice([0, 0, 1, 2, 3, -7]) for _ in range(n)]
            expect = [x for x in nums if x] + [0] * nums.count(0)
            work = list(nums); _S283().moveZeroes(work)
            self.assertEqual(work, expect, repr(nums))

if __name__ == '__main__':
    unittest.main()
