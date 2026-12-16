class Solution:
    def climbStairs(self, n): return __import__('functools').reduce(lambda ab, _: (ab[1], ab[0] + ab[1]), range(n), (1, 1))[0]
